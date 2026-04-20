import requests

BASE_URL = "https://remoteok.com/api"


def scrape_jobs(url: str = BASE_URL) -> list[dict]:
    print(f"[INFO] Fetching jobs from API: {url}")

    try:
        response = requests.get(url, timeout=15)
        response.raise_for_status()

        data = response.json()

        jobs = []

        # first element metadata hota hai, isliye skip karte hain
        for item in data[1:]:
            title = item.get("position", "N/A")
            company = item.get("company", "N/A")
            location = item.get("location", "Worldwide")
            link = "https://remoteok.com" + item.get("url", "")
            date_posted = item.get("date", "N/A")

            jobs.append({
                "title": title,
                "company": company,
                "location": location,
                "link": link,
                "date_posted": date_posted
            })

        print(f"[INFO] Found {len(jobs)} job listings.")

        return jobs

    except Exception as e:
        print(f"[ERROR] Failed to fetch jobs: {e}")
        return []
