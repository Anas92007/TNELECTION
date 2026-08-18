# Deployment Notes

Use Gunicorn to serve the Django application in production. Example command:

```
gunicorn config.wsgi:application --bind 0.0.0.0:8000
```

Ensure environment variables from `.env` are set in the production environment. Collect static files if you serve them via a CDN or web server:

```
python backend/manage.py collectstatic --noinput
```

Use a process manager (systemd, supervisor) or a platform (Heroku, Render) to run Gunicorn.
