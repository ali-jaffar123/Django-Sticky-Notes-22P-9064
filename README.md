# 📝 Django Sticky Notes App

**By: Ali Jaffar (Roll No: 22P-9064)**

## 🌟 Project Overview
This is a fully functional, personalized Sticky Notes web application built using Django. It allows users to register, log in, and securely manage their private collection of notes. Users can create, edit, delete, and view their notes. The app features a UI that resembles real sticky notes, with customized background colors dynamically loaded from the database.

## ✨ Features Implemented
- **User Authentication:** Registration, Login, and secure Logout functionality.
- **CRUD Operations:** Create, Read, Update, and Delete notes seamlessly.
- **Access Control:** Notes are completely private. A user can only see and manage their own notes (`@login_required` implemented).
- **Dynamic UI:** Each note card's background color is fetched from the database, giving it a realistic sticky note feel.
- **Roman Urdu Comments:** Code is properly documented with Roman Urdu comments as per the special assignment requirements.

## 🛠️ Tech Stack
- **Backend:** Python, Django 5.x
- **Database:** SQLite (Default)
- **Frontend:** HTML5, CSS3, Django Templates

## 🚀 Setup & Installation Instructions

Follow these step-by-step instructions to run this project on your local machine:

**1. Open Terminal in Project Folder:**
Ensure you are in the root directory of the project (where manage.py is located).

**2. Create and Activate a Virtual Environment:**
python -m venv .venv
For Windows: .\.venv\Scripts\activate
For Mac/Linux: source .venv/bin/activate

**3. Install Dependencies:**
pip install django

**4. Run Database Migrations:**
python manage.py makemigrations
python manage.py migrate

**5. Start the Development Server:**
python manage.py runserver

**6. Access the Application:**
Open your web browser and navigate to: 
- http://127.0.0.1:8000/register/ (To create a new account) 
- http://127.0.0.1:8000/login/ (If you already have an account)

