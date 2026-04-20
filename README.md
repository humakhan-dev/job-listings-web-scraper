# 🔍 Job Listings Web Scraper

A beginner-friendly yet professional Python project that scrapes remote job listings from [RemoteOK](https://remoteok.com/remote-jobs), filters them by keyword, and exports the results to a CSV file — ready to share or analyze.

---

## 📸 Example Output

```
============================================================
        🔍  JOB LISTINGS WEB SCRAPER
        Powered by requests + BeautifulSoup
============================================================
[INFO] Fetching jobs from: https://remoteok.com/remote-jobs
[INFO] Page fetched successfully (status 200)
[INFO] Found 87 job listings on the page.
[INFO] Total jobs scraped: 87

──────────────────────────────────────────────────────────
  JOB FILTER
──────────────────────────────────────────────────────────
Enter a keyword to filter jobs
(e.g. 'python', 'designer', 'remote')
or press Enter to show all jobs: python

[INFO] Jobs matching 'python': 6

────────────────────────────────────────────────────────────
  PREVIEW — Showing 5 of 6 job(s)
────────────────────────────────────────────────────────────

  [1] Senior Python Developer
      Company  : Acme Corp
      Location : Worldwide
      Posted   : 2024-04-18T10:22:00Z
      Link     : https://remoteok.com/remote-jobs/123456

  [2] Python Backend Engineer
      Company  : DataStack Inc.
      Location : USA Only
      Posted   : 2024-04-17T08:00:00Z
      Link     : https://remoteok.com/remote-jobs/123457
...

[SUCCESS] 6 job(s) exported to: /your/path/jobs.csv
```

---

## 📄 Sample `jobs.csv`

| Job Title | Company | Location | Job Link | Date Posted |
|---|---|---|---|---|
| Senior Python Developer | Acme Corp | Worldwide | https://remoteok.com/... | 2024-04-18T10:22:00Z |
| Python Backend Engineer | DataStack Inc. | USA Only | https://remoteok.com/... | 2024-04-17T08:00:00Z |
| Python Data Scientist | ML Labs | Europe | https://remoteok.com/... | 2024-04-15T14:30:00Z |

---

## ✨ Features

- 🌐 Scrapes live job listings from RemoteOK
- 🔎 Filter jobs by keyword (title, company, or location)
- 📋 Terminal preview of top results
- 💾 One-click export to `jobs.csv`
- 🛡️ Robust error handling (network issues, timeouts, bad HTML)
- 🧱 Clean modular code structure — easy to extend

---

## 🛠️ Technologies Used

| Library | Purpose |
|---|---|
| `requests` | Fetching web pages via HTTP |
| `beautifulsoup4` | Parsing and navigating HTML |
| `csv` (built-in) | Writing structured output to CSV |

---

## 📁 Project Structure

```
job_scraper/
├── main.py          # Entry point — orchestrates the full flow
├── scraper.py       # Fetches and parses job listings from the web
├── filters.py       # Keyword-based filtering logic
├── exporter.py      # Exports results to CSV + terminal preview
├── requirements.txt # Project dependencies
└── README.md        # This file
```

---

## 🚀 Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/your-username/job-scraper.git
cd job-scraper
```

### 2. (Recommended) Create a virtual environment

```bash
# Create
python -m venv venv

# Activate on macOS/Linux
source venv/bin/activate

# Activate on Windows
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ How to Run

```bash
python main.py
```

When prompted, type a keyword (e.g. `python`, `react`, `design`) or press **Enter** to retrieve all jobs.

The results are saved automatically to **`jobs.csv`** in the same directory.

---

## ⚙️ How Each File Works

| File | Description |
|---|---|
| `main.py` | Ties everything together. Calls scraper → filter → exporter in sequence. |
| `scraper.py` | Uses `requests` to download the page and `BeautifulSoup` to extract job fields from HTML tags. |
| `filters.py` | Compares the keyword against each job's title, company, and location (case-insensitive). |
| `exporter.py` | Writes jobs to a CSV file using Python's built-in `csv.DictWriter` and prints a terminal preview. |

---

## 📌 Notes

- The scraper targets [remoteok.com/remote-jobs](https://remoteok.com/remote-jobs), a public job board.
- Website HTML structure can change over time — if scraping stops working, inspect the site and update the CSS selectors in `scraper.py`.
- Always respect a website's `robots.txt` and terms of service before scraping.

---

## 📜 License

MIT License — free to use, modify, and distribute.
