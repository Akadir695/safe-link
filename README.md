# SafeLink 🔗🛡️

[![CI](https://github.com/Akadir695/safe-link/actions/workflows/ci.yml/badge.svg)](https://github.com/Akadir695/safe-link/actions/workflows/ci.yml)

A URL shortener that checks every link for phishing and malware before anyone clicks.


> ✅ **Status:** Stage 1 complete (basic shortener) · 🚧 Next: Stage 2 (click analytics + CI)
> 🚧 **Status:** Stage 2 in progress: tests, Ruff, CI and branch protection done · Next: click analytics

## Why I'm building this

Short links hide where they go, which makes them popular with scammers. SafeLink shortens links like any other shortener, but will also check each destination against threat-intelligence feeds and show visitors a safety preview before redirecting.

I'm also using this project to learn backend development, DevOps and SRE by building, deploying and running a real service.

## ✨ Features

**Working now**
- Shorten any URL into a 6-character code
- Redirect from the short link to the original URL
- Clear 404 page for unknown short links
- Simple web interface

**Planned**
- Click analytics (clicks over time, devices, referrers)
- Phishing and malware checks (Google Safe Browsing + custom rules)
- Safety preview page with an AI summary of the destination
- Deployed on AWS with CI/CD, monitoring and alerts

## ⚙️ How it works

```
Paste URL → POST /shorten → random code → saved in SQLite → short link shown
Visit /{code} → look up code → 307 redirect to original URL (or 404)
```

## 🧰 Tech stack

- **Python 3.12** + **FastAPI**
- **Jinja2** templates
- **SQLite** (moving to PostgreSQL on AWS in Stage 5)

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

## 📁 Project structure

```
app/
├── main.py              # creates the app, runs init_db on startup
├── database.py          # SQLite connection and links table
├── routes/links.py      # web routes: home, shorten, redirect
├── services/shortener.py# logic: generate codes, save and look up links
└── templates/           # HTML pages (base, index, result)
```

## 🧠 Design decisions

- **New code per shorten:** the same URL shortened twice gets two codes, so each share can have its own analytics (Stage 2).
- **`secrets`, not `random`:** short codes are cryptographically random, so they can't be guessed.
- **Parameterised SQL queries:** `?` placeholders prevent SQL injection.
- **404 for unknown codes:** prevents redirect loops and gives a clear error.
- **Routes vs services:** routes handle requests, services hold the logic, so it's easier to test and extend.

## 🗺️ Roadmap

- [x] Stage 1: Basic shortener
- [ ] Stage 2: Click analytics + automated tests (CI)
- [ ] Stage 3: Safety checks + secrets management
- [ ] Stage 4: Preview page + AI + Docker
- [ ] Stage 5: Deploy to AWS with continuous deployment
- [ ] Stage 6: Caching, rate limiting, monitoring and SLOs
- [ ] Stage 7: Scheduled re-checks + Terraform
- [ ] Stage 8: Kubernetes, load testing and chaos experiments