
import os

from flask import (
    Flask,
    jsonify,
    redirect,
    render_template,
    request,
    session,
    url_for,
)

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get(
    "SECRET_KEY", "local-devops-demo-secret-key"
)


def add_numbers(a, b):
    return a + b


def greet(name):
    return f"Hello, {name}!"


@app.route("/", methods=["GET", "POST"])
def home():
    error = None

    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        # Hardcoded credentials are for this local demo only.
        if username == "admin" and password == "admin@123":
            session["username"] = username
            return redirect(url_for("dashboard"))

        error = "Invalid username or password."

    return render_template("login.html", error=error)


@app.route("/dashboard")
def dashboard():
    if session.get("username") != "admin":
        return redirect(url_for("home"))

    return render_template(
        "dashboard.html",
        username=session["username"],
    )


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))


@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

