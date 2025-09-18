from flask import Flask, render_template, request, session, redirect, url_for
from datetime import datetime

app = Flask(__name__)
# In production, use a strong random secret key from env var.
app.secret_key = "dev-secret"  # needed for Flask sessions

def get_guestbook():
    """Return the guestbook list from session, initializing if absent."""
    return session.get("guestbook", [])

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/sign", methods=["GET", "POST"])
def sign():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        if name:
            entry = {
                "name": name,
                "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            guestbook = get_guestbook()
            # latest entries first
            guestbook.insert(0, entry)
            session["guestbook"] = guestbook
            return redirect(url_for("guestbook"))
        # fall through to re-render form with a simple message
        return render_template("sign.html", error="Please enter a name.")
    return render_template("sign.html")

@app.route("/guestbook")
def guestbook():
    entries = get_guestbook()
    return render_template("guestbook.html", entries=entries)

@app.route("/clear", methods=["POST"])
def clear():
    session["guestbook"] = []
    return redirect(url_for("guestbook"))

if __name__ == "__main__":
    # Run with the PyCharm Run button or: python app.py
    app.run(debug=True)
