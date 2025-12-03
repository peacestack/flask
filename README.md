# Contact Form Website (Teaching Project)

Short description
-----------------
Contact Form Website is a minimal, beginner-friendly Flask project demonstrating a contact form that stores messages in SQLite and shows them in a dashboard. It is ideal for demos, learning Flask routing, templates, form handling, and small-scale persistence.

Features
--------
- Modern, responsive UI using Bootstrap 5 (via CDN).
- Contact form (name, email, subject, message) with client & server validation.
- Stores messages in an SQLite database (`messages.db`).
- Simple messages dashboard to view stored messages.
- Extremely well-commented files for education.

Quick setup
-----------
1. Create and activate a virtual environment (Windows PowerShell):

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Initialize the database:

```powershell
python init_db.py
```

4. Run the app (development mode):

```powershell
set FLASK_APP=app.py; flask run
```

Open `http://127.0.0.1:5000` in your browser.

Notes for beginners
-------------------
- Routes: `@app.route('/')` defines the homepage route that accepts GET and POST. POST handles the form submission.
- Templates: Jinja2 templates live in the `templates/` folder. `base.html` provides a shared layout; other templates extend it.
- Forms: The form uses HTML5 validation attributes (`required`, `minlength`) for client-side checks; server-side validation in `app.py` is necessary because client checks can be bypassed.
- Database: This app uses plain `sqlite3` to keep things simple. `init_db.py` creates the `messages` table. In a larger project you would use an ORM (e.g., SQLAlchemy).
- Security: This demo does not include authentication for the dashboard. For real projects add authentication and CSRF protection (Flask-WTF or similar).

How email would work (optional)
-------------------------------
To also send an email when a message is received, you can:

1. Use Python's `smtplib` to connect to an SMTP server (e.g., Gmail, SendGrid).
2. Configure SMTP credentials as environment variables (never hardcode them).
3. In `app.py`, after saving to the DB, send a notification email to the site owner.

Example (conceptual):

```python
import smtplib
from email.message import EmailMessage

msg = EmailMessage()
msg.set_content(message_text)
msg['Subject'] = subject
msg['From'] = sender_email
msg['To'] = owner_email

with smtplib.SMTP_SSL('smtp.example.com', 465) as smtp:
    smtp.login(os.environ['SMTP_USER'], os.environ['SMTP_PASS'])
    smtp.send_message(msg)
```

Optional enhancements (good small projects)
-----------------------------------------
- Add authentication to protect the dashboard (Flask-Login).
- Add pagination, search, and message deletion in the dashboard.
- Use Flask-WTF to manage forms and CSRF protection.
- Replace raw `sqlite3` with SQLAlchemy and add migrations (Flask-Migrate).
- Add file uploads (attachments) with size/type validation.

Presentation blurb (short)
--------------------------
Contact Form Website is a compact, well-documented Flask demo that shows how to accept, validate, store, and review user messages. It has a clean Bootstrap-based UI and is ideal for classroom walkthroughs or portfolio presentations.

Files of interest
-----------------
- `app.py` — main Flask application with routes and validation.
- `init_db.py` — creates the SQLite database and table.
- `templates/` — HTML templates (`base.html`, `index.html`, `dashboard.html`).
- `static/css/style.css` — small custom styles.
- `requirements.txt` — minimal dependencies.

If you want, I can:
- Add authentication to the dashboard.
- Add an example email-sending implementation using environment variables.
- Create short slides or a README-based walkthrough for a presentation.
