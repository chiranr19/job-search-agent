# ✦ @chiranr19 · © 2026 All Rights Reserved · proprietary · sigil:6ZCNZKHIL4UXU47Q
"""Job scraping tool wrapper around JobSpy."""

from google.adk.tools import FunctionTool
from jobspy import scrape_jobs as jobspy_scrape_jobs


def scrape_jobs_tool(
    keywords: str,
    location: str = "USA",
    min_salary: int = 83_000,
    remote_only: bool = False,
    results_per_site: int = 25,
) -> dict:
    """
    Scrape job postings across multiple boards and filter by salary.

    Returns a dict with status, count, and job records ready for the agent.
    """
    try:
        jobs_df = jobspy_scrape_jobs(
            site_name=["indeed", "ziprecruiter", "glassdoor"],
            search_term=keywords,
            location=location,
            results_wanted=results_per_site,
            is_remote=remote_only,
            country_indeed="USA",
        )

        jobs_df = jobs_df[
            (jobs_df["min_amount"] >= min_salary) | (jobs_df["min_amount"].isna())
        ]

        results = (
            jobs_df[
                [
                    "title",
                    "company",
                    "location",
                    "job_url",
                    "min_amount",
                    "max_amount",
                    "description",
                    "date_posted",
                ]
            ]
            .head(50)
            .to_dict("records")
        )

        return {"status": "success", "count": len(results), "jobs": results}
    except Exception as exc:  # noqa: BLE001 - propagate error text
        return {"status": "error", "message": str(exc)}


# Register as ADK tool
scrape_jobs = FunctionTool(func=scrape_jobs_tool)

__all__ = ["scrape_jobs_tool", "scrape_jobs"]
