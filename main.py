# ✦ @chiranr19 · © 2026 All Rights Reserved · proprietary · sigil:6ZCNZKHIL4UXU47Q
"""Programmatic runner for the job-search agent (no `adk web` required).

Usage:
    python main.py
    python main.py "Find remote ML roles paying $45+/hr and tailor my resume for the best fit."

Requires GOOGLE_API_KEY in the environment (see .env.example).
"""

import asyncio
import os
import sys

from dotenv import load_dotenv
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

from job_search_agent.agent import root_agent

load_dotenv()

APP_NAME = "job_search"
USER_ID = "local-user"
SESSION_ID = "local-session"

DEFAULT_QUERY = (
    "Find remote data analyst / ML engineer roles paying $40+/hr, score them "
    "against my profile, and tailor my resume for the single best match."
)


async def run(query: str) -> None:
    if not os.getenv("GOOGLE_API_KEY"):
        sys.exit("GOOGLE_API_KEY is not set. Copy .env.example to .env and add your key.")

    session_service = InMemorySessionService()
    await session_service.create_session(
        app_name=APP_NAME, user_id=USER_ID, session_id=SESSION_ID
    )
    runner = Runner(agent=root_agent, app_name=APP_NAME, session_service=session_service)

    message = types.Content(role="user", parts=[types.Part(text=query)])
    async for event in runner.run_async(
        user_id=USER_ID, session_id=SESSION_ID, new_message=message
    ):
        if event.is_final_response() and event.content and event.content.parts:
            print(event.content.parts[0].text)


if __name__ == "__main__":
    asyncio.run(run(" ".join(sys.argv[1:]) or DEFAULT_QUERY))
