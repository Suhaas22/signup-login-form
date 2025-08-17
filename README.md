# Signup-Login Fullstack Project

A full-stack authentication system with **Django (backend)**, **React (frontend)** and **MongoDB (database)**. 
This project demonstrates user signup, login, and authentication flow with secure practices.

##  Tech Stack
- **Frontend:** React, React Router, Axios, Tailwind CSS 
- **Backend:** Django / Django REST Framework
- **Database:** SQLite (default) / MongoDB 
---

##  Setup Instructions

### Clone the Repository
```bash
git clone https://github.com/<your-username>/signup-login.git
cd signup-login
cd backend
python -m venv venv
venv\Scripts\activate  # ( Windows)
# source venv/bin/activate  ( Mac/Linux )
```
Backend Setup (Django)
```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```
Backend will run on http://127.0.0.1:8000/
Frontend Setup (React)
```bash
cd frontend
npm install
```
Frontend will run on http://localhost:3000/
npm start
