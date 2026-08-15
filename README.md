# Job-Search Agent

A multi-agent job-search assistant built on the [Google Agent Development Kit
(ADK)](https://google.github.io/adk-docs/) with Gemini. It runs a three-stage
pipeline and shares state between stages:

```
JobFinder  ──►  JobMatcher  ──►  ResumeTailor
(discover)      (score fit)      (rewrite resume for the top match)
```

| Stage | Model | Tool | Job |
|---|---|---|---|
| **JobFinder** | gemini-2.5-flash | `scrape_jobs` (JobSpy → Indeed, ZipRecruiter, Glassdoor) | Find roles matching target titles / pay / location |
| **JobMatcher** | gemini-2.5-flash | `filter_by_salary` | Drop under-paying roles, score the rest 1–100 against the candidate profile |
| **ResumeTailor** | gemini-2.5-pro | `tailor_resume` | Rewrite the base resume for the single best match, keyword-aligned, no fabrication |

The candidate profile and `data/base_resume.md` are **synthetic sample data** —
replace them with your own before using this for real applications.

## Setup

```bash
python -m venv venv && source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env         # then add your Gemini API key
```

Get a Gemini API key at <https://aistudio.google.com/apikey>.

## Run

**Interactive (ADK dev UI):**

```bash
adk web        # run from this directory, then open the printed URL and pick "job_search_agent"
```

**Programmatic (one shot):**

```bash
python main.py
python main.py "Find remote ML engineer roles paying $45+/hr and tailor my resume for the best fit."
```

## Project structure

```
main.py                      # Runner-based entry point (python main.py)
requirements.txt
.env.example
job_search_agent/
  __init__.py                # exposes root_agent for `adk web` / `adk run`
  agent.py                   # the 3-stage SequentialAgent (root_agent)
  data/base_resume.md        # synthetic base resume
  tools/
    job_scraper.py           # JobSpy wrapper (Indeed / ZipRecruiter / Glassdoor)
    job_filter.py            # salary + location filter
    resume_tailor.py         # loads the base resume for the tailoring stage
```

## Notes

- **Job sources:** JobSpy scrapes Indeed, ZipRecruiter, and Glassdoor. LinkedIn is
  intentionally excluded — its scraping is rate-limited and unreliable.
- **Tooling:** ADK's built-in `google_search` can't be combined with other tools on
  the same agent, so JobFinder uses the JobSpy `scrape_jobs` tool for discovery.
- **Rate limits:** scraping many boards quickly can get throttled; keep result counts modest.

## License

MIT — see [LICENSE](LICENSE).
