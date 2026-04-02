# Finance Dashboard Backend API

## 👩‍💻 Author

Surabhi G

---

## 📌 Overview

This project is a backend system for a finance dashboard application. It supports user management, financial record tracking, and summary analytics.

---

## 🚀 Features

### 👤 User Management

* Create users
* Assign roles (admin, analyst, viewer)
* Manage user status

### 💰 Financial Records

* Add income and expense entries
* View all records
* Store category, date, and notes

### 📊 Dashboard Analytics

* Total income
* Total expenses
* Net balance

---

## 🛠️ Tech Stack

* Python
* Flask
* SQLite
* SQLAlchemy

---

## 🔗 API Endpoints

### Home

GET /

* Check if server is running

### Users

POST /users → Create user
GET /users → Get all users

### Records

POST /records → Create record
GET /records → Get all records

### Dashboard

GET /dashboard → Get summary (income, expense, balance)

---

## ⚙️ Setup Instructions

1. Install dependencies:
   pip install flask flask_sqlalchemy

2. Create database:
   python
   from app import app, db
   with app.app_context():
   db.create_all()

3. Run server:
   python app.py

---

## 🧪 Testing

* GET APIs tested using browser
* POST APIs tested using Postman

---

## 📌 Assumptions

* SQLite used for simplicity
* No authentication implemented
* Designed for backend evaluation purposes

---

## 🚀 Future Improvements

* Add authentication (JWT)
* Role-based access control
* Filtering and pagination
* Deployment (Render / AWS)

---

## 🎯 Conclusion

This project demonstrates backend development skills including API design, database management, and data processing for analytics.
