
# Flask Freelancing Marketplace (MVC + SQLAlchemy + Tailwind)

A lightweight, ready-to-run freelancing marketplace built with Flask, SQLAlchemy, Jinja2 templates, and TailwindCSS (via CDN).

## Features
- User registration/login (Flask-Login)
- Roles: Client and Freelancer
- User profiles (bio, skills, hourly rate, location, links)
- Projects (post, list, search, view detail)
- Proposals (bid with days, amount, cover letter)
- Messaging (project-scoped threads)
- Reviews (two-sided: client ↔ freelancer)
- Clean MVC using Blueprints per module
- SQLite by default

## Quickstart
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
export FLASK_APP=run.py  # Windows: set FLASK_APP=run.py
flask db_create   # Creates the SQLite DB with tables
flask seed_demo   # (optional) seeds demo users & sample data
flask run
```
Open http://127.0.0.1:5000

## Admin/Test
- Demo client: client@example.com / password
- Demo freelancer: dev@example.com / password

## Notes
- Tailwind is included via CDN for simplicity.
- Email & payments are intentionally out-of-scope; add your provider later.
- This code favors clarity and approachability over heavy robustness.
