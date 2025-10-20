# 📅 UM Calendar Viewer

A self‑hosted viewer for **University of Maribor** timetables. It fetches `.ics` files from the official schedule site, caches them locally, and serves a clean web UI to browse events.

---

## ✨ Features

* Fetches & updates `.ics` timetables from the upstream site
* Caches calendars locally in `calendars/` with metadata in `calendarsMeta.json`
* Minimal REST API

  * `GET /names.json` → list available calendars
  * `GET /cal/<name>.ics` → serve a specific ICS file with correct MIME
* Modern frontend (`index.html`): dropdown picker, monthly grid, event modal
* Efficient updates via **ETag / Last‑Modified** headers to avoid re‑downloading

---

## 🧱 Tech Stack

* **Backend:** Python 3.9+, Flask
* **HTTP:** `requests`
* **Scraping:** `beautifulsoup4`
* **Frontend:** Vanilla HTML/CSS/JS + [`ical.js`](https://github.com/mozilla-comm/ical.js)

---

## 📁 Project Structure

```
.
├── app.py                # Flask server: serves API + frontend
├── getLinks.py           # Scrapes available calendar names from urnik.fov.um.si
├── getFiles.py           # Downloads .ics files and persists metadata
├── calendarsMeta.json    # (generated) ETag/Last-Modified map for calendars
├── index.html            # Frontend (calendar viewer UI)
└── calendars/            # (generated) Stored .ics files
```

---

## ⚙️ Setup (Linux)

```bash
# 0) Python 3.9+ recommended
python3 --version

# 1) Clone the repo
git clone https://github.com/<Denotess>/<um-calendar-viewer>.git
cd <repo-name>

# 2) Optional: virtual environment
python3 -m venv .venv
source .venv/bin/activate

# 3) Install dependencies
pip install -r requirements.txt  # or: pip install Flask requests beautifulsoup4

# 4) (Optional) Prefetch calendars now
python getFiles.py
```

---

## ▶️ Run the App

```bash
python app.py
```

* Server listens on **[http://0.0.0.0:5000](http://0.0.0.0:5000)** (open in your browser).
* On first run, `calendars/` is created automatically.

---

## 🔗 API Endpoints

* `GET /` → Serves `index.html` (the web UI)
* `GET /names.json` → JSON array of available calendar names (without `.ics`)
* `GET /cal/<name>.ics` → Serves the raw ICS for a given calendar

Examples:

```bash
curl http://localhost:5000/names.json
curl -I http://localhost:5000/cal/01---1-letnik-VS-Informacijski-sistemi-Redni.ics
```

---

## 🔄 Updating Calendars

Run the fetcher any time you want to refresh:

```bash
python getFiles.py
```

This will:

* Scrape the latest dropdown names from `urnik.fov.um.si`
* GET each `<name>.ics` and store it under `calendars/`
* Update `calendarsMeta.json` with the latest `ETag` / `Last-Modified`

**Force full refresh:** delete `calendarsMeta.json` and re‑run `getFiles.py`.

---

## 🧰 Configuration

You can tweak a few constants:

* In `getFiles.py`:

  * `baseUrl` → source base for ICS files
  * `calendarsDir` → directory to store `.ics`
  * `metaPath` → metadata file path
* In `app.py`:

  * Flask binds to `0.0.0.0:5000` (adjust if needed)

---

## 🚀 Production Notes

For a quick production run with Gunicorn:

```bash
pip install gunicorn
export WEB_CONCURRENCY=2
gunicorn -w "${WEB_CONCURRENCY:-2}" -b 0.0.0.0:5000 app:app
```

Consider placing **Nginx** in front if exposing publicly.

---

## 🙈 .gitignore (recommended)

Create a `.gitignore` to keep the repo clean:

```gitignore
__pycache__/
*.pyc
calendars/
calendarsMeta.json
*.tmp
.venv/
```

---

## 🧪 Quick Smoke Test

```bash
# 1) Fetch calendars
python getFiles.py

# 2) Start server
python app.py

# 3) Check endpoints
curl -f http://localhost:5000/names.json
# pick a name from the JSON and test its ICS
echo "Use the printed name from above"
```

---

## 🛠 Troubleshooting

* **`ical.js` failed to load:** Ensure internet access (it loads via CDN) and refresh the page.
* **404 on `/cal/<name>.ics`:** Confirm the file exists in `calendars/` or rerun `getFiles.py`.
* **Permission issues writing `calendars/`:** Check directory permissions or run with a user that can write there.

---

## 📜 License

MIT

---

## 🙋 Acknowledgements

ICS data courtesy of the upstream **urnik.fov.um.si** site. This project simply mirrors and displays that data locally.

