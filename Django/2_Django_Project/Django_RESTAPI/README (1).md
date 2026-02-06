# Django Basic Project Setup Guide

This README walks you through creating a **basic Django project** from
scratch.

------------------------------------------------------------------------

## Prerequisites

-   Python 3.10 or higher
-   pip (Python package manager)

Check versions:

``` bash
python --version
pip --version
```

------------------------------------------------------------------------

## Step 1: Create Virtual Environment

``` bash
python -m venv venv
```

Activate it:

### Windows

``` bash
venv\Scripts\activate
```

### macOS / Linux

``` bash
source venv/bin/activate
```

------------------------------------------------------------------------

## Step 2: Install Django

``` bash
pip install django
```

Verify installation:

``` bash
django-admin --version
```

------------------------------------------------------------------------

## Step 3: Create Django Project

``` bash
django-admin startproject myproject
cd myproject
```

Project structure:

    myproject/
    ├── manage.py
    └── myproject/
        ├── settings.py
        ├── urls.py
        ├── asgi.py
        └── wsgi.py

------------------------------------------------------------------------

## Step 4: Run Development Server

``` bash
python manage.py runserver
```

Open browser:

    http://127.0.0.1:8000/

------------------------------------------------------------------------

## Step 5: Create Django App

``` bash
python manage.py startapp core
```

App structure:

    core/
    ├── admin.py
    ├── apps.py
    ├── models.py
    ├── views.py
    ├── migrations/

------------------------------------------------------------------------

## Step 6: Register App

Edit `myproject/settings.py`:

``` python
INSTALLED_APPS = [
    ...
    'core',
]
```

------------------------------------------------------------------------

## Step 7: Create a View

Edit `core/views.py`:

``` python
from django.http import HttpResponse

def home(request):
    return HttpResponse("Hello Django!")
```

------------------------------------------------------------------------

## Step 8: Configure URLs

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

``` bash
python manage.py migrate
```

------------------------------------------------------------------------

## Step 10: Create Superuser (Optional)

``` bash
python manage.py createsuperuser
```

Access admin panel:

    http://127.0.0.1:8000/admin/

------------------------------------------------------------------------

## 🎉 Project Complete

You now have a **basic Django project running**.

------------------------------------------------------------------------

## Next Steps

-   Templates (HTML rendering)
-   Models & Databases
-   Django Admin customization
-   Django REST Framework (APIs)
-   Deployment

Happy Coding 🚀
