# SafeLink 🔗🛡️

A URL shortener with click analytics that checks every link for phishing and malware before anyone clicks.

> 🚧 **Status:** In progress, currently building Stage 1 (basic shortener).

## Why I'm building this

Short links hide where they go, which makes them popular with scammers. SafeLink shortens links like any other shortener, but also checks each destination against threat-intelligence feeds and shows visitors a safety preview before redirecting.

I'm also using this project to learn backend development, DevOps and SRE by building, deploying and running a real service.

## Planned features

- Shorten links, with optional custom names
- Click analytics (clicks over time, devices, referrers)
- Phishing and malware checks (Google Safe Browsing + custom rules)
- Safety preview page with an AI summary of the destination
- Deployed on AWS with CI/CD, monitoring and alerts

## Tech stack

- Python 3.12
- FastAPI
- SQLite (moving to PostgreSQL when deployed)

## Run it locally

Coming soon, once Stage 1 is complete.

## Roadmap

- [ ] Stage 1: Basic shortener
- [ ] Stage 2: Click analytics + automated tests (CI)
- [ ] Stage 3: Safety checks + secrets management
- [ ] Stage 4: Preview page + AI + Docker
- [ ] Stage 5: Deploy to AWS with continuous deployment
- [ ] Stage 6: Caching, rate limiting, monitoring and SLOs
- [ ] Stage 7: Scheduled re-checks + Terraform
- [ ] Stage 8: Kubernetes, load testing and chaos experiments