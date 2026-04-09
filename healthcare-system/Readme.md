# 🏥 Healthcare Appointment System

A simple full-stack project built using **FastAPI (backend)** and **Flask (frontend)** to manage doctor appointments.

---

# 🚀 Features

### 🔐 Authentication

* User & Doctor registration
* Login using username & password
* JWT token-based authentication

### 👥 Roles

* Two roles:
  * **User (Patient)**
  * **Doctor**

### 📅 Appointment System

* Users can book appointments
* Doctors can:
  * Approve
  * Reject appointments
* View appointments

### 🖥️ Frontend (Flask)

* Login page
* Dashboard
* Book appointment page
* View appointments
* Logout functionality

---

# 🧠 Tech Stack

* **Backend:** FastAPI
* **Frontend:** Flask
* **Database:** SQLite
* **ORM:** SQLAlchemy
* **Auth:** JWT
* **API Testing:** Swagger UI / Postman

---

# 📁 Project Structure

```
healthcare-system/
│
├── backend/
│   ├── main.py
│   ├── models/
│   ├── schemas/
│   ├── routes/
│   ├── services/
│   └── auth/
│
├── dashboard/
│   ├── app.py
│   ├── templates/
│   │   ├── login.html
│   │   ├── dashboard.html
│   │   ├── book.html
│   │   └── appointments.html
│
├── healthcare.db
└── README.md
```

---

# ⚙️ Setup Instructions

## 1️⃣ Clone Project

```bash
git clone <your-repo-url>
cd healthcare-system
```

---

## 2️⃣ Create Virtual Environment

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
```

---

## 3️⃣ Install Dependencies

```bash
pip install fastapi uvicorn flask requests sqlalchemy passlib python-jose
```

---

## ▶️ Run Backend (FastAPI)

```bash
uvicorn backend.main:app --reload
```

👉 Open:

```
http://127.0.0.1:8000/docs
```

---

## ▶️ Run Frontend (Flask)

```bash
python dashboard/app.py
```

👉 Open:

```
http://127.0.0.1:5000
```

---

# 🔑 API Endpoints

## Auth

* `POST /auth/register`
* `POST /auth/login`

## User

* `GET /users/profile`

## Doctor

* `GET /doctors/dashboard`

## Appointments

* `POST /appointments/` → Book
* `GET /appointments/my` → View
* `PUT /appointments/{id}` → Approve/Reject

---

# 🧪 How to Use

### 1. Register

Use API:

```
/auth/register
```

---

### 2. Login

* Login from UI or API
* Copy token if using API

---

### 3. Use App

* Book appointment (User)
* View appointments
* Approve/Reject (Doctor)

---

### 4. Logout

* Click logout button in dashboard

---

# 🎯 Key Learnings

* Building REST APIs using FastAPI
* Connecting frontend (Flask) with backend
* Handling authentication using JWT
* Role-based access (user & doctor)
* Database relationships using SQLAlchemy

---

# ⚠️ Notes

* SQLite is used for simplicity
* Doctor and User are stored in the same table
* Role decides access permissions
