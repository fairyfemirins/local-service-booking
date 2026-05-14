from flask import Flask, render_template, request, redirect, url_for, flash
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "supersecretkey")

# Flask-Login setup
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"

# Mock user database
users = {}

class User(UserMixin):
    def __init__(self, id, username, password, role="customer"):
        self.id = id
        self.username = username
        self.password_hash = generate_password_hash(password)
        self.role = role
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

@login_manager.user_loader
def load_user(user_id):
    return users.get(user_id)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        role = request.form.get("role", "customer")
        
        if username in [user.username for user in users.values()]:
            flash("Username already exists!", "danger")
            return redirect(url_for("register"))
        
        user_id = str(len(users) + 1)
        users[user_id] = User(user_id, username, password, role)
        flash("Registration successful! Please log in.", "success")
        return redirect(url_for("login"))
    
    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        
        user = next((user for user in users.values() if user.username == username), None)
        if user and user.check_password(password):
            login_user(user)
            flash("Logged in successfully!", "success")
            return redirect(url_for("index"))
        else:
            flash("Invalid username or password!", "danger")
    
    return render_template("login.html")


@app.route("/logout")
@login_required
def logout():
    logout_user()
    flash("Logged out successfully!", "success")
    return redirect(url_for("index"))


@app.route("/services")
def services():
    # Mock services
    services = [
        {"id": 1, "name": "Plumbing", "description": "Emergency plumbing services", "provider": "John Doe"},
        {"id": 2, "name": "Electrical", "description": "Electrical repairs and installations", "provider": "Jane Smith"},
    ]
    return render_template("services.html", services=services)


@app.route("/book/<service_id>", methods=["GET", "POST"])
@login_required
def book(service_id):
    if request.method == "POST":
        date = request.form.get("date")
        time = request.form.get("time")
        
        # In a real app, save to database
        flash("Booking confirmed!", "success")
        return redirect(url_for("services"))
    
    # Mock service
    service = {"id": service_id, "name": "Sample Service", "description": "Sample Description"}
    return render_template("book.html", service=service)


if __name__ == "__main__":
    app.run(debug=True)