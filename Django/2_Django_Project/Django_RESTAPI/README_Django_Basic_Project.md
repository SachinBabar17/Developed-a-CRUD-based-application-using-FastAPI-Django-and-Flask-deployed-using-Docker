# Django Basic Project Setup Guide (With Full Explanation)

This README explains **step by step** how to create a basic Django
project and **what each step does**.

------------------------------------------------------------------------

## Prerequisites

### What this does

Ensures your system can run Django.

-   **Python 3.10 or higher** -- Django is built using Python
-   **pip** -- Used to install Django and other packages

Check versions:

``` bash
python --version
pip --version
```

------------------------------------------------------------------------

## Step 1: Create Virtual Environment

### What this does

Creates an isolated Python environment for this project.

### Why it is important

-   Prevents dependency conflicts
-   Keeps system Python clean
-   Best practice for Django projects

``` bash
python -m venv venv
```

### Activate Virtual Environment

**Windows**

``` bash
venv\Scripts\activate
```

**macOS / Linux**

``` bash
source venv/bin/activate
```

------------------------------------------------------------------------

## Step 2: Install Django

### What this does

Installs the Django framework inside the virtual environment.

``` bash
pip install django
```

Verify installation:

``` bash
django-admin --version
```

------------------------------------------------------------------------

## Step 3: Create Django Project

### What this does

Creates the main Django project configuration.

``` bash
django-admin startproject myproject
cd myproject
```

### Project Structure

    myproject/
    ├── manage.py
    └── myproject/
        ├── settings.py
        ├── urls.py
        ├── asgi.py
        └── wsgi.py

### File Explanation

-   **manage.py** -- Django command-line utility
-   **settings.py** -- Project settings
-   **urls.py** -- URL routing
-   **asgi.py / wsgi.py** -- Deployment entry points

------------------------------------------------------------------------

## Step 4: Run Development Server

### What this does

Starts Django's built-in development server.

``` bash
python manage.py runserver
```

Open browser:

    http://127.0.0.1:8000/

------------------------------------------------------------------------

## Step 5: Create Django App

### What this does

Creates an application module inside the project.

``` bash
python manage.py startapp core
```

### App Structure

    core/
    ├── admin.py
    ├── apps.py
    ├── models.py
    ├── views.py
    ├── migrations/

------------------------------------------------------------------------

## Step 6: Register App

### What this does

Tells Django to load the app.

Edit `settings.py`:

``` python
INSTALLED_APPS = [
    ...
    'core',
]
```

------------------------------------------------------------------------

## Step 7: Create a View

### What this does

Defines what the user sees in the browser.

Edit `core/views.py`:

``` python
from django.http import HttpResponse

def home(request):
    return HttpResponse("Hello Django!")
```

------------------------------------------------------------------------

## Step 8: Configure URLs

### What this does

Connects URLs to views.

Edit `myproject/urls.py`:

``` python
from django.contrib import admin
from django.urls import path
from core.views import home

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home),
]
```

------------------------------------------------------------------------

## Step 9: Apply Migrations

### What this does

Creates database tables required by Django.

``` bash
python manage.py migrate
```

------------------------------------------------------------------------

## Step 10: Create Superuser (Optional)

### What this does

Creates an admin user to manage the site.

``` bash
python manage.py createsuperuser
```

Admin panel:

    http://127.0.0.1:8000/admin/

------------------------------------------------------------------------

## 🎉 Project Complete

You now have: - A working Django project - One app - A homepage view -
Admin panel access - Database setup

------------------------------------------------------------------------

## Next Steps

-   Templates (HTML)
-   Models & Databases
-   Django Admin customization
-   Django REST Framework (APIs)
-   Deployment

Happy Coding 🚀
