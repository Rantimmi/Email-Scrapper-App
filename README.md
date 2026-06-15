# 📧 Email Scraper Web App

A Flask web application that scrapes email addresses from any public website and lets you download the results in `.txt`, `.json`, and `.csv` formats.

---

## Features

- Enter any public website URL and extract all email addresses from it
- Displays results instantly on the page
- Downloads extracted emails in three formats: TXT, JSON, CSV
- Clean, modern UI with a glassmorphism dark theme

---

## Project Structure

```
email_scraper/
├── app.py               # Flask backend — routes and scraping logic
├── templates/
│   └── index.html       # Frontend HTML with Jinja2 templating
├── static/
│   └── style.css        # App styling
├── downloads/           # Saved output files (auto-generated on first scrape)
├── requirements.txt
└── README.md
```

---

## Installation

**1. Clone or download the project**

```bash
git clone https://github.com/rantimmi/email-scraper.git
cd email-scraper
```

**2. Create and activate a virtual environment**

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Create the downloads folder** (if it doesn't exist)

```bash
mkdir downloads
```

---

## Usage

**1. Start the Flask server**

```bash
python app.py
```

**2. Open your browser and go to**

```
http://127.0.0.1:5000
```

**3. Enter a website URL and click Scrape**

Results will display on the page. Use the download buttons to save the emails as TXT, JSON, or CSV.

---

## Output Files

All files are saved to the `downloads/` folder after each scrape:

| File | Format |
|------|--------|
| `emails.txt` | One email per line |
| `emails.json` | JSON array of emails |
| `emails.csv` | CSV with `email` header column |

---

## Dependencies

| Package | Purpose |
|---------|---------|
| `flask` | Web framework |
| `httpx` | HTTP requests |
| `beautifulsoup4` | HTML parsing |

---

## Notes

- Only works on **publicly accessible** pages — pages behind login walls won't be scraped
- Some websites block automated requests; results may vary
- Duplicate emails are automatically removed from results

---

## License

MIT License — free to use and modify.
