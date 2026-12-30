# SafeLink 🔗🛡️

[![CI](https://github.com/Akadir695/safe-link/actions/workflows/ci.yml/badge.svg)](https://github.com/Akadir695/safe-link/actions/workflows/ci.yml)

A URL shortener with click analytics. Phishing and malware checks are coming next.

> 🚧 **Status:** Stage 2 complete (v0.2.0) · Next: link safety checks

![Stats page showing total clicks and a chart of the last 7 days](docs/stats-page.png)

## Why I'm building this

Short links hide where they go, which makes them popular with scammers. SafeLink shortens links like any other shortener, but will also check each destination against threat-intelligence feeds and show visitors a safety preview before redirecting.

I'm also using this project to learn backend development, DevOps and SRE by building, deploying and running a real service.

## ✨ Features

**Working now**
- Shorten any URL into a 6-character code
- Redirect from the short link to the original URL
- Record every click with its time, browser and referrer
- Stats page for each link: total clicks, clicks per day, top browsers and top referrers
- Bar chart of the last 7 days
- Clear 404 page for unknown short links

**Planned**
- Phishing and malware checks (Google Safe Browsing + custom rules)
- Safety preview page with an AI summary of the destination
- Deployed on AWS with CI/CD, monitoring and alerts

## ⚙️ How it works

```
Paste URL → POST /shorten → random code → saved in SQLite → short link shown
Visit /{code} → look up code → save the click → 307 redirect to original URL (or 404)
Visit /stats/{code} → query the clicks table → stats page with chart (or 404)
```

## 🧰 Tech stack

- **Python 3.12** + **FastAPI**
- **Jinja2** templates, **CSS** and **Chart.js**
- **SQLite** (moving to PostgreSQL on AWS in Stage 5)
- **pytest**, **Ruff** and **GitHub Actions**

## 🚀 Run it locally

```bash
git clone https://github.com/Akadir695/safe-link.git
cd safe-link
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
fastapi dev app/main.py
```

Open http://127.0.0.1:8000, paste a long URL and click **Shorten**.

## ✅ Run the tests

```bash
python -m pytest
```

GitHub Actions runs Ruff and the tests on every pull request, and `main` only accepts changes that pass.

## 📁 Project structure

```
app/
├── main.py               # creates the app, runs init_db on startup
├── database.py           # SQLite connection, links and clicks tables
├── routes/links.py       # web routes: home, shorten, redirect, stats
├── services/shortener.py # generate codes, save and look up links, save clicks
├── services/stats.py     # queries for the stats page
├── static/               # CSS and chart JavaScript
└── templates/            # HTML pages (base, index, result, stats)
tests/                    # pytest tests, each with its own temporary database
```

## 🧠 Design decisions

- **New code per shorten:** the same URL shortened twice gets two codes, so each share has its own analytics.
- **One row per click:** a separate `clicks` table makes it possible to group by day, browser and referrer.
- **No IP addresses stored:** the analytics don't need them, so SafeLink doesn't collect them.
- **Isolated test database:** every test uses a temporary file, so tests never touch real data.
- **`secrets`, not `random`:** short codes are cryptographically random, so they're hard to guess.
- **Parameterised SQL queries:** `?` placeholders prevent SQL injection.
- **404 for unknown codes:** prevents redirect loops and gives a clear error.
- **Routes vs services:** routes handle requests, services hold the logic, so it's easier to test and extend.

## 🗺️ Roadmap

- [x] Stage 1: Basic shortener
- [x] Stage 2: Click analytics + automated tests (CI)
- [ ] Stage 3: Safety checks + secrets management
- [ ] Stage 4: Preview page + AI + Docker
- [ ] Stage 5: Deploy to AWS with continuous deployment
- [ ] Stage 6: Caching, rate limiting, monitoring and SLOs
- [ ] Stage 7: Scheduled re-checks + Terraform
- [ ] Stage 8: Kubernetes, load testing and chaos experiments