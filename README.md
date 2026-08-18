# Tamil Nadu Election Intelligence & Prediction Platform — Backend

This repository contains the Django REST API backend for the Tamil Nadu Election Intelligence & Prediction Platform.

Stack:
- Python 3.12+
- Django
- Django REST Framework
- PostgreSQL

Setup (quick):

1. Create virtualenv
   - `python -m venv venv`
   - Windows: `venv\Scripts\activate`
2. Install dependencies
   - `pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and fill values
4. Create PostgreSQL database and set env vars
5. Run migrations
   - `python backend/manage.py makemigrations`
   - `python backend/manage.py migrate`
6. Create superuser
   - `python backend/manage.py createsuperuser`
7. Run server
   - `python backend/manage.py runserver`
