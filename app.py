"""Contact Form Website - Flask app

This is a simple, well-commented Flask application used for teaching beginners.
It provides a homepage with a contact form and a messages dashboard that
shows messages stored in an SQLite database.

Run guide (short):
  1. python -m venv venv
  2. venv\Scripts\Activate.ps1
  3. pip install -r requirements.txt
  4. python init_db.py
  5. flask run

This file demonstrates Flask routes, request handling, templates, and
basic server-side validation. See README.md for more details.
"""

from flask import Flask, render_template, request, redirect, url_for, flash, g
import sqlite3
import os
from datetime import datetime

# Configuration
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "messages.db")

app = Flask(__name__)
# For real projects, use a secure secret key stored in environment variables
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "dev-secret-key")


def get_db():
    """Open a connection to the SQLite database.

    We store the connection on `g` so it can be reused within the request.
    The `row_factory` makes rows behave like dicts which is convenient for templates.
    """
    if "db" not in g:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        g.db = conn
    return g.db


@app.teardown_appcontext
def close_db(exception):
    """Close the database connection at the end of the request."""
    db = g.pop("db", None)
    if db is not None:
        db.close()


def validate_contact_form(name, email, subject, message):
    """Validate contact form inputs on the server side.

    Return a list of error messages (empty if valid). This demonstrates
    explicit, easy-to-follow validation logic for beginners.
    """
    errors = []
    if not name or len(name.strip()) < 2:
        errors.append("Please enter your name (at least 2 characters).")
    if not email or "@" not in email or len(email.strip()) < 5:
        errors.append("Please enter a valid email address.")
    if not subject or len(subject.strip()) < 3:
        errors.append("Please enter a subject (at least 3 characters).")
    if not message or len(message.strip()) < 5:
        errors.append("Please enter a message (at least 5 characters).")
    return errors


@app.route("/", methods=["GET", "POST"])
def index():
    """Homepage with contact form.

    GET: Render the form. POST: Validate and store the message, then redirect.
    We use `flash` to provide user feedback. Client-side validation is handled
    in the template; server-side validation is essential because client-side
    checks can be bypassed.
    """
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        subject = request.form.get("subject", "").strip()
        message = request.form.get("message", "").strip()

        # Server-side validation
        errors = validate_contact_form(name, email, subject, message)
        if errors:
            # Keep form values so user does not need to retype
            for err in errors:
                flash(err, "danger")
            return render_template(
                "index.html",
                form_data={"name": name, "email": email, "subject": subject, "message": message},
            )

        # Save to database using parameterized query to avoid SQL injection
        db = get_db()
        db.execute(
            "INSERT INTO messages (name, email, subject, message, created_at) VALUES (?, ?, ?, ?, ?)",
            (name, email, subject, message, datetime.utcnow().isoformat()),
        )
        db.commit()

        # Show success message and redirect to prevent form resubmission
        flash("Message sent successfully — thank you!", "success")
        return redirect(url_for("index"))

    # GET request
    return render_template("index.html")


@app.route("/dashboard")
def dashboard():
    """Messages dashboard.

    This route retrieves messages from the database and renders them. In a
    production system you should protect this route (authentication/authorization).
    """
    db = get_db()
    cur = db.execute("SELECT id, name, email, subject, message, created_at FROM messages ORDER BY created_at DESC")
    messages = cur.fetchall()
    return render_template("dashboard.html", messages=messages)


if __name__ == "__main__":
    # When running directly, ensure DB exists (helpful for beginners)
    if not os.path.exists(DB_PATH):
        print("Database not found — run `python init_db.py` to create it.")
    app.run(debug=True)
