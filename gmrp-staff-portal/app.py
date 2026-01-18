from flask import Flask, render_template, redirect, request, session
from google_sheets import get_company_data
from auth import login_required, check_login
from audit import log_action

app = Flask(__name__)
app.secret_key = "e4c9b0a1f8d9c2b7e8a0fcb9c2d4a1f9b7e8d0c1a9f4e2d3c1b8a9e0f7d6c5"

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        if check_login(request.form["username"], request.form["password"]):
            session["user"] = request.form["username"]
            log_action(session["user"], "Logged in")
            return redirect("/home")
    return render_template("login.html")

@app.route("/home")
@login_required
def home():
    return render_template("home.html")

@app.route("/dashboard")
@login_required
def dashboard():
    stats = get_company_data("overall")
    return render_template("dashboard.html", stats=stats)

@app.route("/company/<name>")
@login_required
def company(name):
    data = get_company_data(name)
    return render_template("company.html", name=name, data=data)

@app.route("/logout")
def logout():
    user = session.get("user")
    session.clear()
    if user:
        log_action(user, "Logged out")
    return redirect("/")
