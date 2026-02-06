# Django CRUD Application

## Overview

This is a **Django-based CRUD (Create, Read, Update, Delete) application** to manage users.
It allows you to:

- **Add users** with name, email, and age.
- **Retrieve and display** all users.
- **Edit user information**.
- **Delete users**.

This project uses Django’s **ORM** to interact with an SQLite database.

---

## Features

1. Create new users.
2. View all users in a list.
3. Edit existing users.
4. Delete users.
5. Simple web interface using HTML templates.

---

## Dependencies

- Python 3.8+
- Django 4.x (or latest version compatible with your Python)
- SQLite (default database with Django, no setup required)

---

## Installation & Setup

1. **Clone the repository** (or copy your project folder):

```bash
git clone <repository-url>
cd CRUD_Django
```

2. **Create and activate a virtual environment** (Windows example):

```bash
python -m venv .venv
.venv\Scripts\activate
```

On Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

3. **Install Django**:

```bash
pip install django
```

4. **Check Python and Django versions**:

```bash
python --version
python -m django --version
```

5. **Add your app to `INSTALLED_APPS`** in `settings.py`:

```python
INSTALLED_APPS = [
    ...
    'users',
]
```

---

## Database Setup

1. **Make migrations** for the `users` app:

```bash
python manage.py makemigrations
```

2. **Apply migrations** to create tables:

```bash
python manage.py migrate
```

3. **Check database tables** (optional, SQLite example):

```bash
python manage.py dbshell
.tables
```

You should see `users_user` listed.

---

## Running the Server

Start the Django development server:

```bash
python manage.py runserver
```

Visit the application in your browser:

```
http://127.0.0.1:8000/
```

---

## How to Use the Application

### 1. Add a User

- Click the **“Add User”** button (or navigate to the add user form).
- Enter **Name**, **Email**, and **Age**.
- Submit to save the user in the database.

### 2. View Users

- The **home page** displays all users in a table.
- You can see **Name**, **Email**, and **Age**.

### 3. Edit a User

- Click the **Edit** button next to a user.
- Update the details in the form.
- Submit to save changes.

### 4. Delete a User

- Click the **Delete** button next to a user.
- Confirm deletion.
- User will be removed from the database.

---

## Folder Structure

```
CRUD_Django/
│
├─ users/
│   ├─ migrations/
│   │  └─ __init__.py
│   ├─ templates/
│   │  └─ users.html
│   ├─ models.py
│   ├─ views.py
│   ├─ urls.py
│   └─ forms.py (if using Django forms)
│
├─ CRUD_Django/
│   ├─ settings.py
│   ├─ urls.py
│   └─ wsgi.py
│
├─ db.sqlite3
└─ manage.py
```

---

## Sample Code Snippets

### Model (`models.py`)

```python
from django.db import models

class User(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    age = models.IntegerField()

    def __str__(self):
        return self.name
```

### View (`views.py`)

```python
from django.shortcuts import render, redirect, get_object_or_404
from .models import User

def home(request):
    users = User.objects.all()
    return render(request, 'users.html', {'users': users})

def add_user(request):
    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']
        age = request.POST['age']
        User.objects.create(name=name, email=email, age=age)
        return redirect('home')
    return render(request, 'add_user.html')
```

### Template (`users.html`)

```html
<!DOCTYPE html>
<html>
<head>
    <title>Users List</title>
</head>
<body>
    <h1>All Users</h1>
    <a href="{% url 'add_user' %}">Add User</a>
    <table border="1">
        <tr>
            <th>Name</th>
            <th>Email</th>
            <th>Age</th>
            <th>Actions</th>
        </tr>
        {% for user in users %}
        <tr>
            <td>{{ user.name }}</td>
            <td>{{ user.email }}</td>
            <td>{{ user.age }}</td>
            <td>
                <a href="{% url 'edit_user' user.id %}">Edit</a> |
                <a href="{% url 'delete_user' user.id %}">Delete</a>
            </td>
        </tr>
        {% endfor %}
    </table>
</body>
</html>
```

---

## Dependencies Summary

- Django (install via `pip install django`)  
- Python 3.8+  
- SQLite (default with Django)  

---

## Troubleshooting

1. **No such table error**  
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

2. **App not recognized**  
   - Add `'users'` to `INSTALLED_APPS` in `settings.py`.

3. **Server errors**  
   - Check terminal for exact traceback.  
   - Ensure templates and URLs are correctly linked.

---

## Conclusion

This Django application allows you to **perform full CRUD operations on user data** with a simple web interface. It is easy to extend by adding **forms, validations, or styling** as needed.

