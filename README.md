# ASI Global Travel

A travel booking and enquiry website for ASI Global Travel, an Indian travel company.

## What it does

Customers browse 47 tours in 36 destinations, read destination guides with photos, search by length, trip type and budget, use the trip planner and travel quiz, plan group trips where friends vote, estimate costs, send enquiries, and sign in to save trips and see the enquiries they sent.

Staff use the admin to manage enquiries (status, assignment, follow-ups), quotes (with PDF download), packages, prices, currency rates, destination guides and photos, reviews, call slots, the Terms and Conditions page, and owner reports.

## Technology

- Backend: Django and Django REST Framework (Python)
- Frontend: React and Vite (JavaScript)
- Database: SQLite for local work, PostgreSQL for a live site
- Trip planner: rule-based, so it works with no AI. An optional AI model (Ollama or Claude) is used only when the rules find nothing.

## Run locally

Requirements: Python 3.11 or newer, Node.js 18 or newer, Git.

The backend runs on http://127.0.0.1:8000 and the frontend on http://localhost:5173. The frontend sends every /api, /admin, /media and /static request to the backend automatically (see `frontend/vite.config.js`), so start the backend first and keep both windows open.

### 1. Backend (window 1)

Windows (PowerShell):

    cd backend
    python -m venv .venv
    .venv\Scripts\activate
    pip install -r requirements.txt
    $env:USE_SQLITE="1"; $env:DJANGO_DEBUG="1"; $env:DJANGO_SECRET_KEY="local-dev-key"; $env:AI_ASYNC="0"
    python manage.py migrate
    python manage.py setup_global_travel
    python manage.py setup_currencies
    python manage.py import_catalogue
    python manage.py createsuperuser
    python manage.py runserver

macOS / Linux:

    cd backend
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    export USE_SQLITE=1 DJANGO_DEBUG=1 DJANGO_SECRET_KEY=local-dev-key AI_ASYNC=0
    python manage.py migrate
    python manage.py setup_global_travel
    python manage.py setup_currencies
    python manage.py import_catalogue
    python manage.py createsuperuser
    python manage.py runserver

Notes:

- Each new backend window needs the environment variables again (the `$env:` or `export` line).
- You only need to run the setup, import and createsuperuser commands the first time. After that, the next time you start the backend you only need the environment variables and `python manage.py runserver`.
- `migrate` also sets the Terms and Conditions text and removes the old Privacy and Cancellation pages.

### 2. Frontend (window 2)

    cd frontend
    npm install
    npm run dev

On Windows PowerShell, if `npm` is blocked, use `npm.cmd install` and `npm.cmd run dev`.

Optional: copy `frontend/.env.example` to `frontend/.env` to set the fallback WhatsApp number or a Google Analytics