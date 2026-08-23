# ✦ @chiranr19 · © 2026 All Rights Reserved · proprietary · sigil:6ZCNZKHIL4UXU47Q
"""Resume tailoring tool."""

from pathlib import Path

from google.adk.tools import FunctionTool


def tailor_resume_tool(job_description: str, job_title: str, company_name: str) -> dict:
    """
    Prepare inputs for the LLM to tailor the resume to a specific job.

    Loads the base resume and passes context to the agent without fabricating details.
    """
    base_resume_path = Path(__file__).parent.parent / "data" / "base_resume.md"
    base_resume = base_resume_path.read_text(encoding="utf-8")

    return {
        "base_resume": base_resume,
        "target_job": job_title,
        "target_company": company_name,
        "job_requirements": job_description,
        "instruction": "Tailor this resume for the specified role",
    }


tailor_resume = FunctionTool(func=tailor_resume_tool)

__all__ = ["tailor_resume_tool", "tailor_resume"]
