import argparse
import csv
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent
FIELDS = [
    "title_match",
    "cv_fit",
    "fit_reason",
    "verify_before_applying",
    "status",
    "applied_on",
    "follow_up_on",
    "notes",
    "site",
    "title",
    "company",
    "location",
    "date_posted",
    "job_url",
]
TRACKING_FIELDS = (
    "cv_fit",
    "fit_reason",
    "verify_before_applying",
    "status",
    "applied_on",
    "follow_up_on",
    "notes",
)


def title_match(title: str, role: str) -> str:
    normalized_title = re.sub(r"[^a-z0-9]+", " ", title.lower()).strip()
    normalized_role = re.sub(r"[^a-z0-9]+", " ", role.lower()).strip()
    if normalized_role and normalized_role in normalized_title:
        return "Strong"
    if any(word in normalized_title.split() for word in normalized_role.split()):
        return "Review"
    return "Low"


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Build or refresh a job-application tracker from JobSpy results."
    )
    parser.add_argument("--input", type=Path, default=ROOT / "jobs.csv")
    parser.add_argument("--output", type=Path, default=ROOT / "applications.csv")
    parser.add_argument("--role", default="Product Manager")
    args = parser.parse_args()

    with args.input.open(newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        if not reader.fieldnames or not {"title", "job_url"}.issubset(reader.fieldnames):
            raise ValueError("Input CSV must contain title and job_url columns.")
        jobs = list(reader)

    previous = {}
    if args.output.exists():
        with args.output.open(newline="", encoding="utf-8-sig") as file:
            for row in csv.DictReader(file):
                if row.get("job_url"):
                    previous[row["job_url"]] = row

    seen = set()
    tracker = []
    for job in jobs:
        url = (job.get("job_url") or "").strip()
        if not url or url in seen:
            continue
        seen.add(url)
        old = previous.get(url, {})
        row = {field: job.get(field, "") or "" for field in FIELDS}
        row["title_match"] = title_match(row["title"], args.role)
        row.update({field: old.get(field, "") for field in TRACKING_FIELDS})
        if not row["status"]:
            row["status"] = "To review"
        tracker.append(row)

    priority = {"High": 0, "Medium": 1, "Conditional": 2, "Low": 3, "": 4}
    tracker.sort(
        key=lambda row: (
            priority.get(row["cv_fit"], 4),
            {"Strong": 0, "Review": 1, "Low": 2}[row["title_match"]],
            row["site"],
            row["title"].lower(),
        )
    )

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(tracker)

    counts = {match: sum(row["title_match"] == match for row in tracker) for match in ("Strong", "Review", "Low")}
    cv_fit_counts = {
        match: sum(row["cv_fit"] == match for row in tracker)
        for match in ("High", "Medium", "Conditional", "Low")
    }
    print(
        f"Wrote {len(tracker)} unique jobs to {args.output} "
        f"(title match: {counts['Strong']} strong, {counts['Review']} review, "
        f"{counts['Low']} low; résumé fit: {cv_fit_counts['High']} high, "
        f"{cv_fit_counts['Medium']} medium, {cv_fit_counts['Conditional']} conditional, "
        f"{cv_fit_counts['Low']} low)."
    )


if __name__ == "__main__":
    main()
