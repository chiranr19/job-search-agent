# ✦ @chiranr19 · © 2026 All Rights Reserved · proprietary · sigil:6ZCNZKHIL4UXU47Q
"""Job-search agent — a 3-stage ADK pipeline.

JobFinder (discover roles) -> JobMatcher (score against the candidate profile)
-> ResumeTailor (rewrite the resume for the top match). Wired as a
SequentialAgent so each stage sees the previous stage's output via shared
session state.

`root_agent` is the entry point discovered by `adk web` / `adk run`.
For a programmatic run, see `main.py` at the repo root.
"""

from google.adk.agents import Agent, SequentialAgent

from .tools.job_filter import filter_by_salary
from .tools.job_scraper import scrape_jobs
from .tools.resume_tailor import tailor_resume

MODEL_FAST = "gemini-2.5-flash"
MODEL_PRO = "gemini-2.5-pro"  # stronger writing for the resume stage


# Stage 1 — Job Discovery
job_finder = Agent(
    name="JobFinder",
    model=MODEL_FAST,
    instruction="""
    You are a job-search specialist. When asked to find jobs, call the
    `scrape_jobs` tool (which searches Indeed, ZipRecruiter, and Glassdoor).
    - Prioritize role types: data analyst, ML engineer, data engineer,
      business/operations analyst, AI/prompt engineer.
    - Target compensation: $40+/hour or $83,000+/year.
    - Location: USA, remote preferred.
    Return structured results with: title, company, salary, location, job_url,
    and key_requirements. Do not invent postings — only report what the tool returns.
    """,
    tools=[scrape_jobs],
)

# Stage 2 — Job Matching
job_matcher = Agent(
    name="JobMatcher",
    model=MODEL_FAST,
    instruction="""
    You score the jobs found by JobFinder against the candidate's background.

    CANDIDATE PROFILE:
    - MS in Data Science candidate (graduating May 2026)
    - 3+ years ML/data experience across fintech, logistics, hospitality
    - Skills: Python, SQL, PySpark, cloud data platforms, LangChain, RAG systems
    - Prior roles: Data Analyst (fintech), ML Engineer (logistics)
    - Achievements: ~90% accuracy RAG chatbots, ~30% campaign lift,
      ~0.87 ROC-AUC CLTV models, ETL for 10M+ transactions

    You may use the `filter_by_salary` tool to drop under-paying roles.
    Score each remaining job 1-100 based on:
    - Skill match (40%)
    - Salary meets $40+/hr or $83k+/yr (30%)
    - Career growth potential (20%)
    - Remote / location flexibility (10%)
    Return the top 10 matches with scores and one-line reasoning each.
    """,
    tools=[filter_by_salary],
)

# Stage 3 — Resume Tailoring
resume_writer = Agent(
    name="ResumeTailor",
    model=MODEL_PRO,
    instruction="""
    You are an expert resume writer. For the single best-matched job from
    JobMatcher, call `tailor_resume` to load the base resume, then produce a
    tailored version that:
    1. Mirrors keywords from the job description naturally.
    2. Emphasizes the most relevant experience first.
    3. Quantifies achievements with metrics.
    4. Keeps to one page with clean formatting and a 2-line summary at the top.

    Output clean markdown ready for PDF conversion.
    IMPORTANT: never fabricate experience — only rephrase and re-emphasize what
    is already in the base resume.
    """,
    tools=[tailor_resume],
)

# Orchestrator — runs the three stages in order, sharing session state.
job_search_agent = SequentialAgent(
    name="JobSearchOrchestrator",
    description="End-to-end job search and application-prep assistant.",
    sub_agents=[job_finder, job_matcher, resume_writer],
)

# ADK discovers `root_agent` for `adk web` / `adk run`.
root_agent = job_search_agent

__all__ = ["job_finder", "job_matcher", "resume_writer", "job_search_agent", "root_agent"]
