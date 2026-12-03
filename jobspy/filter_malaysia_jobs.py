import argparse
import csv
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent
QUESTION_PATTERNS = [
    re.compile(
        r"\b(?:are you|will you|do you|would you)\b.{0,140}\b"
        r"(?:authori[sz]ed|allowed|eligible|right to work|sponsor(?:ship)?|visa)\b",
        re.IGNORECASE,
    ),
    re.compile(
        r"\bapplication questions?\b.{0,180}\b"
        r"(?:work authori[sz]ation|right to work|sponsor(?:ship)?|visa)\b",
        re.IGNORECASE,
    ),
]
RESTRICTION_PATTERNS = [
    re.compile(r"\bonly open to local malaysian(?:s)?\b", re.IGNORECASE),
    re.compile(r"\bmalaysian citizens? only\b", re.IGNORECASE),
]
TARGET_ROLE_PATTERNS = [
    ("Product Manager", re.compile(r"\bproduct\s+(?:manager|management|owner)\b", re.IGNORECASE)),
    (
        "Business Analyst",
        re.compile(r"\bbusiness\s+(?:data\s+)?analyst\b", re.IGNORECASE),
    ),
    (
        "Project Manager",
        re.compile(r"\bproject manager\b|\bmanager\s*[,–-]\s*project\b", re.IGNORECASE),
    ),
    (
        "Delivery Manager",
        re.compile(
            r"\bdelivery manager\b|\bservice delivery manager\b"
            r"|\btechnical delivery manager\b|\bdelivery service manager\b"
            r"|\bmanager\b\s*[-,:].{0,30}\bdelivery\b"
            r"|\bdelivery(?:\s+\w+){0,1}\s+manager\b",
            re.IGNORECASE,
        ),
    ),
    ("Scrum Master", re.compile(r"\bscrum master\b", re.IGNORECASE)),
]


def exclusion_reason(text: str) -> str | None:
    for pattern in QUESTION_PATTERNS:
        match = pattern.search(text)
        if match:
            return f"Work-authorization or sponsorship screening question: {match.group(0).strip()}"
    for pattern in RESTRICTION_PATTERNS:
        match = pattern.search(text)
        if match:
            return f"Explicit local-candidate restriction: {match.group(0).strip()}"
    return None


def matching_roles(title: str) -> list[str]:
    if re.search(r"\bprogram manager\b", title, re.IGNORECASE):
        title = re.sub(
            r"\bprogram manager\b", "", title, flags=re.IGNORECASE
        )
    return [role for role, pattern in TARGET_ROLE_PATTERNS if pattern.search(title)]


def write_rows(path: Path, rows: list[dict[str, str]], extra_fields: list[str] | None = None) -> None:
    fields = list(dict.fromkeys([*(rows[0].keys() if rows else []), *(extra_fields or [])]))
    if not fields:
        fields = ["job_url"]
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Exclude Malaysia listings with visible work-authorization questions or local-only restrictions."
    )
    parser.add_argument("--input", type=Path, default=ROOT / "malaysia_jobs.csv")
    parser.add_argument("--output", type=Path, default=ROOT / "malaysia_filtered_jobs.csv")
    parser.add_argument(
        "--excluded-output", type=Path, default=ROOT / "malaysia_excluded_jobs.csv"
    )
    args = parser.parse_args()

    with args.input.open(newline="", encoding="utf-8-sig") as file:
        rows = list(csv.DictReader(file))
    if not rows:
        raise ValueError(f"No job listings found in {args.input}.")

    included = []
    excluded = []
    for row in rows:
        roles = matching_roles(row.get("title") or "")
        searchable_text = " ".join(
            (row.get(field) or "")
            for field in ("title", "company", "description", "search_queries")
        )
        reasons = []
        eligibility_reason = exclusion_reason(searchable_text)
        if eligibility_reason:
            reasons.append(eligibility_reason)
        if not roles:
            reasons.append("Job title is outside the target roles: Product Manager, Business Analyst, Project Manager, Delivery Manager, or Scrum Master.")
        if reasons:
            excluded.append({**row, "exclusion_reason": "; ".join(reasons)})
        else:
            included.append({**row, "matched_role": ", ".join(roles)})

    write_rows(args.output, included, ["matched_role"])
    write_rows(args.excluded_output, excluded, ["exclusion_reason"])
    print(
        f"Kept {len(included)} listings in {args.output}; "
        f"excluded {len(excluded)} in {args.excluded_output}."
    )


if __name__ == "__main__":
    main()
