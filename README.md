> **© 2026 Chiranjeev (@chiranr19) — All Rights Reserved.** This project is **source-available for viewing only**; it is *not* open source. No copying, reuse, modification, deployment, or redistribution of any part of it (or its underlying ideas) without prior written permission — see [LICENSE](./LICENSE) and [SIGNATURE](./SIGNATURE). Prospective employers and collaborators are welcome to read the code.  ·  authorship sigil `6ZCN·ZKHI·L4UX·U47Q`

# Job-Search Agent

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Google ADK](https://img.shields.io/badge/Google-ADK-4285F4?logo=google&logoColor=white)
![Gemini](https://img.shields.io/badge/Gemini-2.5-8E75B2?logo=googlegemini&logoColor=white)
![License](https://img.shields.io/badge/license-proprietary-F6465D)

A multi-agent job-search assistant built on the [Google Agent Development Kit
(ADK)](https://google.github.io/adk-docs/) with Gemini. Three specialised agents run
in sequence, each consuming the previous stage's output through shared session state.

```mermaid
flowchart LR
    U([User query]) --> F
    subgraph Pipeline [SequentialAgent: JobSearchOrchestrator]
      direction LR
      F[JobFinder<br/>gemini-2.5-flash<br/>scrape_jobs] --> M[JobMatcher<br/>gemini-2.5-flash<br/>filter_by_salary]
      M --> T[ResumeTailor<br/>gemini-2.5-pro<br/>tailor_resume]
    end
    T --> R([Tailored resume<br/>markdown])
    style T fill:#8E75B2,color:#fff
```

| Stage | Model | Tool | Job |
|---|---|---|---|
| **JobFinder** | gemini-2.5-flash | `scrape_jobs` (JobSpy → Indeed, ZipRecruiter, Glassdoor) | Find roles matching target titles / pay / location |
| **JobMatcher** | gemini-2.5-flash | `filter_by_salary` | Drop under-paying roles, score the rest 1–100 against the candidate profile |
| **ResumeTailor** | gemini-2.5-pro | `tailor_resume` | Rewrite the base resume for the top match, keyword-aligned, no fabrication |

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
- **Tooling:** ADK's built-in `google_search` can't be combined with other tools on the
  same agent, so JobFinder uses the JobSpy `scrape_jobs` tool for discovery.
- **Rate limits:** scraping many boards quickly can get throttled; keep result counts modest.

## License

**Proprietary — All Rights Reserved.** Source-available for viewing only; not open source. No use, copy, or reuse without written permission. See [LICENSE](LICENSE).