# Flask User Management Application

## Overview
This Flask application provides a complete User Management System with:
- Web-based UI
- RESTful APIs
- SQLite database
- SQLAlchemy ORM
- Swagger (Flasgger) API documentation

The application supports full CRUD operations (Create, Read, Update, Delete).

---

## What This Script Does
- Starts a Flask web server
- Connects to a SQLite database (users.db)
- Automatically creates the User table
- Provides:
  - Browser UI for managing users
  - REST APIs for programmatic access
  - Swagger UI for API testing and documentation

---

## Dependencies

Install required packages:

pip install flask flask-sqlalchemy flasgger

| Dependency | Purpose |
|----------|--------|
| Flask | Web framework |
| Flask-SQLAlchemy | ORM for database |
| Flasgger | Swagger documentation |

---

## Project Structure
project/
│
├── app.py
├── users.db
└── README.md

---

## How to Execute the Script

### Step 1: Get the Code
git clone <repository-url>
cd project

### Step 2: (Optional) Create Virtual Environment
python -m venv venv
source venv/bin/activate
venv\Scripts\activate

### Step 3: Install Dependencies
pip install flask flask-sqlalchemy flasgger

### Step 4: Run the Application
python app.py

---

## Application URLs

| Feature | URL |
|------|----|
| Web UI | http://127.0.0.1:5000/ |
| REST API | http://127.0.0.1:5000/users |
| Swagger UI | http://127.0.0.1:5000/apidocs |

---

## Steps Performed by the Application

### Application Startup
- Flask initializes configuration
- SQLAlchemy connects to SQLite database
- User table is created if missing

### UI Operations
- Create new user
- View all users
- Edit user
- Delete user

### API Operations
- POST /users
- GET /users
- GET /users/<id>
- PUT /users/<id>
- DELETE /users/<id>

---

## Application Flow
1. User sends request (UI or API)
2. Flask route handles request
3. SQLAlchemy performs database operation
4. Response returned as HTML or JSON

---

## Notes
- Debug mode enabled for development
- SQLite used for simplicity
- Not production-ready without enhancements

---

## Author
Sachin Babar
