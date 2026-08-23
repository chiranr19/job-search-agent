# ✦ @chiranr19 · © 2026 All Rights Reserved · proprietary · sigil:6ZCNZKHIL4UXU47Q
"""Salary and location filter tool."""

import re
from typing import Iterable, List, Optional


def _parse_salary(salary: str) -> tuple[Optional[float], Optional[float]]:
    """
    Roughly parse salary strings into hourly and yearly estimates.
    Returns (hourly, yearly) where values may be None if not inferable.
    """
    if not salary:
        return None, None

    cleaned = salary.replace(",", "").lower()
    # Capture numeric portions; supports ranges like "40-60" or "$45/hr"
    range_match = re.findall(r"\$?\s*([\d.]+)", cleaned)
    if not range_match:
        return None, None

    # Use the high end of the provided range for a conservative filter.
    try:
        value = float(range_match[-1])
    except ValueError:
        return None, None

    is_hourly = "hour" in cleaned or "/hr" in cleaned or "hr" in cleaned
    is_yearly = "year" in cleaned or "/yr" in cleaned or "yr" in cleaned or "annum" in cleaned

    if is_hourly:
        hourly = value
        yearly = hourly * 2080  # 52 weeks * 40 hours
        return hourly, yearly

    if is_yearly:
        yearly = value
        hourly = yearly / 2080
        return hourly, yearly

    # If units are unknown, return the numeric value as yearly fallback.
    return None, value


def filter_by_salary(
    jobs: Iterable[dict],
    min_hourly: float = 40.0,
    min_yearly: float = 83_000.0,
    allowed_locations: Optional[List[str]] = None,
    remote_preferred: bool = True,
) -> list[dict]:
    """
    Filter job dictionaries by salary and optional location preferences.

    Each job dict is expected to contain at least `salary` and `location`.
    """
    allowed_locations_normalized = (
        [loc.lower() for loc in allowed_locations] if allowed_locations else None
    )
    results: list[dict] = []

    for job in jobs or []:
        salary_text = job.get("salary", "") if isinstance(job, dict) else ""
        location_text = job.get("location", "") if isinstance(job, dict) else ""

        hourly, yearly = _parse_salary(salary_text) if salary_text else (None, None)

        meets_salary = False
        if hourly is not None and hourly >= min_hourly:
            meets_salary = True
        if yearly is not None and yearly >= min_yearly:
            meets_salary = True

        if not meets_salary:
            continue

        location_normalized = location_text.lower()
        if remote_preferred and "remote" in location_normalized:
            results.append(job)
            continue

        if allowed_locations_normalized:
            if any(loc in location_normalized for loc in allowed_locations_normalized):
                results.append(job)
        else:
            results.append(job)

    return results


__all__ = ["filter_by_salary"]
