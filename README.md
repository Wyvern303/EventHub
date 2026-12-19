# EventHub

Django 5 and REST Framework conference API. Use Python 3.12 and PowerShell.

```powershell
python -m venv venv
.\venv\Scripts\python -m pip install -r requirements.txt
$env:SECRET_KEY = python -c "import secrets; print(secrets.token_hex(48))"
.\venv\Scripts\python manage.py migrate
.\venv\Scripts\python seed.py
.\venv\Scripts\python manage.py createsuperuser
.\venv\Scripts\python manage.py test
.\venv\Scripts\python manage.py runserver
```

Keep the same terminal open or set SECRET_KEY in a local .env file.
Import EventHub_API_Tests.postman_collection.json and set email and password
locally. Use HTTP Basic authentication on localhost only, and HTTPS elsewhere.
The category variable defaults to 1 on a fresh database. Check GET /api/categories/
for the web-dev ID if using an existing database. Run the collection in order.
Create saves the event ID for later requests. Delete removes that test event.

GET /api/events/ returns active events with category and organizer details.
Use ?category=web-dev, ?deals=true or ?overbooked=true. Deals include prices
below 50 or any web-dev event. Overbooked counts registrations above capacity.
POST creates an event for the signed-in organizer. GET /api/events/{id}/
reads a record, including inactive records. PUT, PATCH and DELETE require
the organizer or staff. Attendees are maintained through the ORM.
The API exposes their count and keeps attendee identities private.
