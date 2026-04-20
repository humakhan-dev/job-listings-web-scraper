"""
filters.py
----------
Contains functions to filter job listings based on user input.

Filtering is case-insensitive and checks the keyword against
the job title, company name, and location fields.
"""


def filter_jobs(jobs: list[dict], keyword: str) -> list[dict]:
    """
    Filters a list of job dictionaries by a keyword.

    The keyword is matched (case-insensitively) against:
        - Job title
        - Company name
        - Location

    Args:
        jobs    : List of job dicts (from scraper.py)
        keyword : Search term entered by the user

    Returns:
        A filtered list of job dicts that match the keyword.
        If keyword is empty, all jobs are returned.
    """
    if not keyword.strip():
        # No filter — return everything
        return jobs

    keyword_lower = keyword.strip().lower()
    matched = []

    for job in jobs:
        # Check if the keyword appears in any of the key fields
        searchable_text = " ".join([
            job.get("title", ""),
            job.get("company", ""),
            job.get("location", ""),
        ]).lower()

        if keyword_lower in searchable_text:
            matched.append(job)

    return matched


def prompt_keyword() -> str:
    """
    Prompts the user to enter a keyword for filtering.

    Returns:
        The keyword string entered by the user (may be empty).
    """
    print("\n" + "─" * 50)
    print("  JOB FILTER")
    print("─" * 50)
    keyword = input(
        "Enter a keyword to filter jobs\n"
        "(e.g. 'python', 'designer', 'remote') \n"
        "or press Enter to show all jobs: "
    ).strip()
    return keyword
