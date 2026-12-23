# CareTrack (`akilli-takip-sistemi`)

A Django-based personal appointment and medication tracking web application with user authentication, privacy isolation, automated tests, and load testing via Locust.

## Tech Stack
- Backend: Django 6.1.4 (Python)
- Database: SQLite
- Testing: Django Test Framework & Locust

## Setup Instructions
1. `git clone https://github.com/ernkrkt10/akilli-takip-sistemi.git`
2. `cd akilli-takip-sistemi`
3. `python -m venv venv`
4. `.\venv\Scripts\Activate.ps1`
5. `pip install -r requirements.txt`
6. `python manage.py migrate`
7. `python manage.py runserver`

## Running Tests
- All tests: `python manage.py test -v 2`
- Endpoint tests: `python manage.py test core.tests.test_auth_endpoints core.tests.test_appointment_endpoints core.tests.test_medication_endpoints -v 2`
- E2E tests: `python manage.py test core.tests.test_e2e_workflows -v 2`

## Load Testing
- `locust -f locustfile.py --host=http://127.0.0.1:8000`
