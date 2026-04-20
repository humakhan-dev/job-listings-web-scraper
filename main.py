"""
main.py
-------
Entry point for the Job Listings Web Scraper.

Run this file to start the application:
    python main.py

Flow:
    1. Scrape job listings from remoteok.com
    2. Ask the user for a keyword filter
    3. Display a preview of matching jobs
    4. Export the results to jobs.csv
"""

from scraper import scrape_jobs
from filters import filter_jobs, prompt_keyword
from exporter import export_to_csv, print_jobs_preview


def print_banner() -> None:
    """Prints a welcome banner when the program starts."""
    print("\n" + "=" * 60)
    print("        🔍  JOB LISTINGS WEB SCRAPER")
    print("        Powered by requests + BeautifulSoup")
    print("=" * 60)


def main():
    print_banner()

    # ── Step 1: Scrape jobs ───────────────────────────────────────
    jobs = scrape_jobs()

    if not jobs:
        print("\n[ERROR] Could not retrieve any job listings.")
        print("        Please check your internet connection and try again.")
        return

    print(f"\n[INFO] Total jobs scraped: {len(jobs)}")

    # ── Step 2: Filter by keyword ─────────────────────────────────
    keyword = prompt_keyword()
    filtered = filter_jobs(jobs, keyword)

    if keyword:
        print(f"\n[INFO] Jobs matching '{keyword}': {len(filtered)}")
    else:
        print(f"\n[INFO] Showing all {len(filtered)} jobs (no filter applied).")

    # ── Step 3: Preview results in the terminal ───────────────────
    print_jobs_preview(filtered)

    # ── Step 4: Export to CSV ─────────────────────────────────────
    if filtered:
        export_to_csv(filtered)
    else:
        print("\n[INFO] No jobs to export. Try a different keyword.")

    print("\n[DONE] Thank you for using the Job Scraper! 🚀\n")


if __name__ == "__main__":
    main()
