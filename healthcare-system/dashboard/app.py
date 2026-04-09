from flask import Flask, render_template, request, redirect, session
import requests

app = Flask(__name__)
app.secret_key = "secret"

BASE_URL = "http://backend:8000"


# 🟢 Home → Login
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        data = {
            "username": request.form["username"],
            "password": request.form["password"],
            "role": request.form["role"]
        }

        res = requests.post(f"{BASE_URL}/auth/login", json=data)

        if res.status_code == 200:
            token = res.json()["access_token"]
            session["token"] = token
            return redirect("/dashboard")

        return "Login failed"

    return render_template("login.html")


# 🟢 Dashboard
@app.route("/dashboard")
def dashboard():
    if "token" not in session:
        return redirect("/")   # 🔒 not logged in

    return render_template("dashboard.html")


# 🟢 Book Appointment
@app.route("/book", methods=["GET", "POST"])
def book():
   
    if request.method == "POST":
        token = session.get("token")
        if "token" not in session:
         return redirect("/")

        headers = {
            "Authorization": f"Bearer {token}"
        }

        data = {
            "doctor_id": int(request.form["doctor_id"]),
            "appointment_time": request.form["time"]
        }

        res = requests.post(
            f"{BASE_URL}/appointments/",
            json=data,
            headers=headers
        )

        return res.text

    return render_template("book.html")

@app.route("/appointments", methods=["GET", "POST"])
def appointments():
    token = session.get("token")

    if not token:
        return redirect("/")

    headers = {
        "Authorization": f"Bearer {token}"
    }

    # 🔴 Handle approve/reject
    if request.method == "POST":
        appt_id = request.form["appt_id"]
        status = request.form["status"]

        requests.put(
            f"{BASE_URL}/appointments/{appt_id}?status={status}",
            headers=headers
        )

        return redirect("/appointments")

    # 🟢 Fetch appointments
    res = requests.get(
        f"{BASE_URL}/appointments/my",
        headers=headers
    )

    data = res.json()

    return render_template("appointments.html", appointments=data)

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        data = {
            "username": request.form["username"],
            "password": request.form["password"],
            "role": request.form["role"]
        }

        res = requests.post(f"{BASE_URL}/auth/register", json=data)

        return res.text

    return render_template("register.html")

@app.route("/logout")
def logout():
    session.clear()   # ✅ removes token
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
