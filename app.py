import os
import hmac
from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "local-demo-secret-change-before-deploy")

# Demo-only account. Set DEMO_USERNAME and DEMO_PASSWORD as Render environment variables.
DEMO_USERNAME = os.environ.get("DEMO_USERNAME", "testuser")
DEMO_PASSWORD_HASH = generate_password_hash(
    os.environ.get("DEMO_PASSWORD", "MyPassword123")
)

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        username_ok = hmac.compare_digest(username, DEMO_USERNAME)
        password_ok = check_password_hash(DEMO_PASSWORD_HASH, password)

        if username_ok and password_ok:
            session["logged_in"] = True
            session["username"] = username
            return redirect(url_for("dashboard"))

        flash("Incorrect username or password.", "error")

    return render_template("login.html")

@app.route("/dashboard")
def dashboard():
    if not session.get("logged_in"):
        return redirect(url_for("login"))
    return render_template("dashboard.html", username=session.get("username"))

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
