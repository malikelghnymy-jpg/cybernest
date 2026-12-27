# CYBERNEST
Run locally (Python 3.10+):

    python -m venv .venv
    source .venv/bin/activate        # Windows PowerShell: .venv\Scripts\Activate.ps1
    pip install -r requirements.txt
    export DEBUG=1                   # PowerShell: $env:DEBUG="1"
    python manage.py migrate
    python manage.py runserver

Open http://127.0.0.1:8000. Tests: `python manage.py test`.
`.env.example` lists the variables; set them in your shell or host (the file is not loaded automatically).

## Security notes (not yet production ready)
- Rate limiting is in memory and per process; use a shared cache in production.
- Production also needs a static file server, PostgreSQL and a longer HSTS period once HTTPS is confirmed.
