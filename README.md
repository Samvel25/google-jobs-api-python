# Google Jobs API in Python: job listings by title and city, as CSV

Give a job title, a city and a country; get one row per job with the company, location, posting date, salary when the listing shows one, and the apply link.
It calls the [Google Jobs Actor on Apify](https://apify.com/mainspring/google-jobs-scraper) and writes a CSV.

## Quick start

```bash
git clone https://github.com/Samvel25/google-jobs-api-python
cd google-jobs-api-python
pip install -r requirements.txt
export APIFY_TOKEN=your_token    # Apify Console > Settings > API & Integrations
python main.py --query "data engineer" --location "New York" --country us --out jobs.csv
```

Options: `--query`, `--location` (a city or region; empty for the whole country), `--country` (two-letter code: us, gb, ca, in, de, fr, es...), `--max-jobs` (1 to 100, default 10), `--max-usd` (the run stops once it has charged this much; default 1.00), `--out`.

`--dataset <id>` reads the results of a run you already have instead of starting a new one, so it costs nothing. It also takes a dataset exported as a `.json` file.

## Example output

"data engineer" in New York, collected 2026-12-16. First 5 of 10 rows from [sample-output.csv](sample-output.csv) (the CSV also has the job board and the apply link):

| title | company | location | posted | salary |
|---|---|---|---|---|
| Data Engineering Developer | DEPARTMENT OF CORRECTION | East Elmhurst, NY | 2026-12-15 | $110K–$120K a year |
| Data Engineering | Mphasis | New York, NY | 2026-12-15 | |
| Data Warehouse Engineer / Full-Stack Data Developer Onsite NYC - 5631 | Benchmark IT - Technology Talent | New York, NY | 2026-12-14 | |
| Tax Technology and Transformation - Finance Transformation - Data Engineer - Senior | EY | New York, NY | 2026-12-14 | |
| Staff Data Engineer - Semantic Layer/Ontology | Robots and Pencils | Anywhere | 2026-12-14 | $175K–$225K a year |

`posted` is a date worked out from Google's "1 day ago". The Actor returns more fields than this script keeps (full description, every apply option, job highlights); see the Actor page for the full list.

## Price

The Actor is paid per job returned: $2.50 per 1,000 jobs on Apify's Free plan, $1.40 on Bronze, $1.20 on Silver, $1.00 on Gold, plus $0.002 per search that returns jobs. Searches with no jobs and duplicate jobs are not charged. The run above (1 search, 10 jobs) cost $0.027 on the Free plan. Current prices: [apify.com/mainspring/google-jobs-scraper](https://apify.com/mainspring/google-jobs-scraper).

## Get new jobs in Slack with n8n

The same search can run every weekday morning in n8n and post each new job to a Slack channel, with jobs already sent skipped and not charged.

---

Built by the author of the Actor. The Actor is paid per result; a free Apify account's monthly credit covers small runs.
