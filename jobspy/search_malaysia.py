import argparse
import csv
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DEFAULT_ROLES = [
    "Product Manager",
    "Business Analyst",
    "Project Manager",
    "Delivery Manager",
    "Scrum Master",
]
DEFAULT_SITES = ["linkedin", "indeed", "seek", "bayt"]


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Search JobSpy-supported boards for roles in Malaysia."
    )
    parser.add_argument(
        "--role",
        action="append",
        help="Role to search; repeat to search multiple roles. Defaults to the five saved roles.",
    )
    parser.add_argument("--location", default="Malaysia")
    parser.add_argument(
        "--site",
        action="append",
        help="Board to search; repeat to add boards. Defaults to LinkedIn, Indeed, SEEK, and Bayt.",
    )
    parser.add_argument("--results-per-site", type=int, default=5)
    parser.add_argument("--output", type=Path, default=ROOT / "malaysia_jobs.csv")
    args = parser.parse_args()

    if args.results_per_site < 1:
        parser.error("--results-per-site must be greater than zero.")

    roles = args.role or DEFAULT_ROLES
    sites = args.site or DEFAULT_SITES
    cli_name = "jobspy.exe" if sys.platform == "win32" else "jobspy"
    local_cli = ROOT / ".venv" / ("Scripts" if sys.platform == "win32" else "bin") / cli_name
    cli = str(local_cli) if local_cli.exists() else shutil.which(cli_name)
    if not cli:
        raise FileNotFoundError(
            "JobSpy CLI was not found. Install the requirements in jobspy/.venv first."
        )

    listings_by_url = {}

    with tempfile.TemporaryDirectory(prefix="jobspy-malaysia-") as temp_dir:
        for index, role in enumerate(roles):
            output = Path(temp_dir) / f"search-{index}.csv"
            command = [
                cli,
                role,
                "--site",
                ",".join(sites),
                "--location",
                args.location,
                "--country-indeed",
                "Malaysia",
                "-n",
                str(args.results_per_site),
                "-o",
                str(output),
            ]
            print(f"Searching {role} in {args.location} on {', '.join(sites)}...")
            result = subprocess.run(command, stdout=subprocess.DEVNULL, check=False)
            if result.returncode != 0:
                print(
                    f"Search failed for {role} (exit code {result.returncode}).",
                    file=sys.stderr,
                )
                continue
            with output.open(newline="", encoding="utf-8-sig") as file:
                role_jobs = list(csv.DictReader(file))
            for listing in role_jobs:
                listing["search_query"] = role
                url = listing.get("job_url")
                key = url or "|".join(
                    str(listing.get(field, ""))
                    for field in ("site", "title", "company", "location")
                )
                if key not in listings_by_url:
                    listing["search_queries"] = role
                    listings_by_url[key] = listing
                else:
                    existing = listings_by_url[key]
                    queries = existing.get("search_queries", "").split(", ")
                    if role not in queries:
                        queries.append(role)
                    existing["search_queries"] = ", ".join(queries)
            print(f"Found {len(role_jobs)} rows for {role}.")

    if not listings_by_url:
        raise RuntimeError("No jobs were returned. Check the warnings above and try again later.")

    args.output.parent.mkdir(parents=True, exist_ok=True)
    listings = list(listings_by_url.values())
    fieldnames = list(dict.fromkeys(field for listing in listings for field in listing))
    with args.output.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(listings)
    print(f"Saved {len(listings)} unique job listings to {args.output}.")


if __name__ == "__main__":
    main()
