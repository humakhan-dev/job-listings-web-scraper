"""
exporter.py
-----------
Handles exporting job listings to a CSV file.

Uses Python's built-in `csv` module — no extra dependencies needed.
"""

import csv
import os


# ─────────────────────────────────────────────
# Constants
# ─────────────────────────────────────────────

OUTPUT_FILE = "jobs.csv"

CSV_HEADERS = ["Job Title", "Company", "Location", "Job Link", "Date Posted"]


# ─────────────────────────────────────────────
# Export Function
# ─────────────────────────────────────────────

def export_to_csv(jobs: list[dict], filename: str = OUTPUT_FILE) -> bool:
    """
    Writes a list of job dictionaries to a CSV file.

    Args:
        jobs     : List of job dicts to export
        filename : Name/path of the output CSV file

    Returns:
        True if export succeeded, False otherwise.
    """
    if not jobs:
        print("[WARNING] No jobs to export. CSV file will not be created.")
        return False

    try:
        with open(filename, mode="w", newline="", encoding="utf-8") as csv_file:
            writer = csv.DictWriter(
                csv_file,
                fieldnames=["title", "company", "location", "link", "date_posted"],
            )

            # Write a human-friendly header row
            writer.writerow({
                "title": "Job Title",
                "company": "Company",
                "location": "Location",
                "link": "Job Link",
                "date_posted": "Date Posted",
            })

            # Write each job as a row
            for job in jobs:
                writer.writerow(job)

        # Show the absolute path so the user knows exactly where the file is
        abs_path = os.path.abspath(filename)
        print(f"\n[SUCCESS] {len(jobs)} job(s) exported to: {abs_path}")
        return True

    except PermissionError:
        print(f"[ERROR] Permission denied: Cannot write to '{filename}'.")
    except OSError as e:
        print(f"[ERROR] File system error: {e}")

    return False


def print_jobs_preview(jobs: list[dict], max_preview: int = 5) -> None:
    """
    Prints a formatted preview of jobs to the terminal.

    Args:
        jobs        : List of job dicts
        max_preview : Maximum number of jobs to print (default: 5)
    """
    if not jobs:
        print("\n[INFO] No matching jobs found.")
        return

    print(f"\n{'─' * 60}")
    print(f"  PREVIEW — Showing {min(max_preview, len(jobs))} of {len(jobs)} job(s)")
    print(f"{'─' * 60}")

    for i, job in enumerate(jobs[:max_preview], start=1):
        print(f"\n  [{i}] {job.get('title', 'N/A')}")
        print(f"      Company  : {job.get('company', 'N/A')}")
        print(f"      Location : {job.get('location', 'N/A')}")
        print(f"      Posted   : {job.get('date_posted', 'N/A')}")
        print(f"      Link     : {job.get('link', 'N/A')}")

    if len(jobs) > max_preview:
        print(f"\n  ... and {len(jobs) - max_preview} more job(s) in the CSV file.")

    print(f"{'─' * 60}")
