# JobSpy job search

This is a standalone local setup of [JobSpy](https://github.com/speedyapply/JobSpy) for searching job postings. It does not change the portfolio site or submit applications.

The latest search results are available in [results.md](results.md). The raw CSV is saved locally as `jobs.csv`.
The uploaded CV has been reviewed against these results in [cv_match_report.md](cv_match_report.md), and the [application tracker](applications.csv) includes match notes and follow-up fields.
Draft cover letters for the strongest matches are in [application_drafts.md](application_drafts.md); review and personalize them before sending.
For the Malaysia search, see [malaysia_results.md](malaysia_results.md) and the [CV direction review](malaysia_cv_direction.md).

Build a prioritized application tracker from the results:

```bash
python jobspy/build_tracker.py --role "Product Manager"
```

This writes [`applications.csv`](applications.csv), sorting by reviewed CV fit when available and otherwise by title match. It keeps your fit notes, status, applied date, follow-up date, and notes when refreshed. New postings only get a title-based match until reviewed against your CV; verify the full listing before applying.

## Install

Python 3.10 or newer is required. From the repository root, create and activate a virtual environment, then install JobSpy:

```bash
python3 -m venv jobspy/.venv
source jobspy/.venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r jobspy/requirements.txt
```

On Windows PowerShell, activate it with:

```powershell
jobspy\.venv\Scripts\Activate.ps1
```

## Search all supported job boards

Replace the example role and location with your own. The result count is requested **per site**; JobSpy searches the selected sites concurrently and saves results to `jobspy/jobs.csv`.

```bash
jobspy "software engineer" \
  --site linkedin,indeed,zip_recruiter,glassdoor,seek,naukri,hellowork,bayt,bdjobs \
  --location "Melbourne" \
  --country-indeed Australia \
  -n 20 \
  -o jobspy/jobs.csv
```

To see all options:

```bash
jobspy --help
```

Choose a location supported by the boards you select. SEEK needs a supported country (for example Australia, Singapore, or Malaysia); Indeed, Glassdoor, and SEEK use the `country_indeed` setting to select their country site. Scraping availability and results depend on each job board. Follow the boards' terms and rate limits.

JobSpy finds postings; it does not apply for jobs. Review listings and apply through the employer or job board.

## Search the five target roles in Malaysia

Run this from the repository root to search Product Manager, Business Analyst, Project Manager, Delivery Manager, and Scrum Master roles on LinkedIn, Indeed, SEEK, and Bayt:

```bash
jobspy/.venv/bin/python jobspy/search_malaysia.py
```

The script saves unique results to `jobspy/malaysia_jobs.csv`. It requests five results per board per role by default. Change the count with `--results-per-site 10`, or pass a different location with `--location "Kuala Lumpur"`. Glassdoor and other region-limited boards are omitted where JobSpy does not list Malaysia as supported.

Keep listings whose titles match the target role families and filter out visible work-authorization/sponsorship questions or explicit local-Malaysian-only restrictions:

```bash
jobspy/.venv/bin/python jobspy/filter_malaysia_jobs.py
```

The filtered list is `jobspy/malaysia_filtered_jobs.csv` and includes a `matched_role` column; unrelated titles and eligibility exclusions are recorded in `jobspy/malaysia_excluded_jobs.csv`. The raw board results remain in `jobspy/malaysia_jobs.csv`. JobSpy cannot see questions that only appear inside an application form.

See [malaysia_prep_priorities.md](malaysia_prep_priorities.md) for the CV-based shortlist, prep points, and excluded listings.
