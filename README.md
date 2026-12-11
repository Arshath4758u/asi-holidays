# ASI Global Travel

A travel booking and enquiry website for ASI Global Travel, an Indian travel company.

## What it does

Customers browse 47 tours in 36 destinations, read destination guides with photos, search by length, trip type and budget, use the trip planner and travel quiz, plan group trips where friends vote, estimate costs, send enquiries, and sign in to save trips and see the enquiries they sent.

Staff use the admin to manage enquiries (status, assignment, follow-ups), quotes (with PDF download), packages, prices, currency rates, destination guides and photos, reviews, call slots, policy pages, and owner reports.

## Technology

- Backend: Django and Django REST Framework (Python)
- Frontend: React and Vite (JavaScript)
- Database: SQLite for local work, PostgreSQL for a live site
- Trip planner: rule-based, so it works with no AI. An optional AI model (Ollama or Claude) is used only when the rules find nothing.

## Run locally

Requirements: Python 3.11 or newer, Node.js 18 or newer, Git.

Backend, in window 1:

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

Frontend, in window 2:

    cd frontend
    npm.cmd install
    npm.cmd run dev

Open:

- Website: http://localhost:5173
- Staff admin: http://127.0.0.1:8000/admin/

Each new backend window needs the three $env lines again.

## Tests

    cd backend
    python manage.py test

The suite has 97 backend tests, including planner accuracy checks.

## Management commands

- setup_global_travel: sets contact details. Safe to repeat.
- setup_currencies: adds currencies. Rates start unset and off.
- import_catalogue: imports the 47 tours in INR and resets tour tags. It does not change policy pages.
- seed_sample: adds six sample packages for testing.
- make_call_slots: creates bookable call slots for a consultant.
- follow_up_due: lists enquiries whose follow-up date has arrived.
- export_broadcast_list: exports contacts who agreed to be contacted and have not unsubscribed.

## Policies

Policy text is edited in the admin under Policy pages. The import command does not change it.

## Known gaps

- Terms and conditions: confirm which terms apply (Travel Club Holidays with Kuwaiti law, or ASI Global Travel with Indian law) before going live.
- Prices: catalogue prices are converted from KD to INR at 1 KWD = 299.18 INR. Confirm the final rupee prices with the client.
- Destination photos, tour tags and general destination facts need checking before publishing.
- Email (enquiry alerts and password reset) needs an email server.
- Customer sign-in by SMS or WhatsApp code is not built. Sign-in uses email and password.
