# FastAPI CRUD Users API

This is a complete **FastAPI CRUD application** to manage users. It allows you to **Create, Read, Update, and Delete (CRUD)** users with in-memory storage. You can test the API using **Swagger UI** or **curl commands**.

---

## Table of Contents

1. [Dependencies](#dependencies)
2. [Installation](#installation)
3. [Running the Application](#running-the-application)
4. [API Endpoints](#api-endpoints)
5. [Using curl](#using-curl)
6. [Using Swagger UI](#using-swagger-ui)
7. [Examples](#examples)

---

## Dependencies

The following Python packages are required:

* Python 3.8+
* FastAPI
* Uvicorn
* Pydantic

You can install them using pip:

```bash
pip install fastapi uvicorn
```

---

## Installation

1. Create a project folder, for example:

```bash
C:\Users\YourName\Desktop\FastAPI_CRUD
```

2. Create `main.py` and copy the full CRUD code:

```python
# main.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI()

users_db = []

class User(BaseModel):
    id: int
    name: str
    email: str
    age: int

@app.post("/users/", response_model=User)
def create_user(user: User):
    for u in users_db:
        if u.id == user.id:
            raise HTTPException(status_code=400, detail="User ID already exists")
        if u.email == user.email:
            raise HTTPException(status_code=400, detail="Email already exists")
    users_db.append(user)
    return user

@app.get("/users/", response_model=List[User])
def get_users():
    return users_db

@app.get("/users/{user_id}", response_model=User)
def get_user(user_id: int):
    for user in users_db:
        if user.id == user_id:
            return user
    raise HTTPException(status_code=404, detail="User not found")

@app.put("/users/{user_id}", response_model=User)
def update_user(user_id: int, updated_user: User):
    for index, user in enumerate(users_db):
        if user.id == user_id:
            for u in users_db:
                if u.email == updated_user.email and u.id != user_id:
                    raise HTTPException(status_code=400, detail="Email already exists")
            users_db[index] = updated_user
            return updated_user
    raise HTTPException(status_code=404, detail="User not found")

@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    for index, user in enumerate(users_db):
        if user.id == user_id:
            users_db.pop(index)
            return {"detail": "User deleted successfully"}
    raise HTTPException(status_code=404, detail="User not found")
```

---

## Running the Application

1. Open **CMD** in your project folder:

```cmd
cd C:\Users\YourName\Desktop\FastAPI_CRUD
```

2. Run the server using **uvicorn**:

```cmd
uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

* `--reload` → automatically reloads the server on code changes.
* `--host 127.0.0.1` → runs locally.
* `--port 8000` → port number for the server.

3. The server will run and be accessible at:

```
http://127.0.0.1:8000
```

4. Access the **Swagger UI** for testing endpoints:

```
http://127.0.0.1:8000/docs
```

5. Access **ReDoc documentation**:

```
http://127.0.0.1:8000/redoc
```

---

## API Endpoints

| Method | Endpoint    | Description         | Request Body     |
| ------ | ----------- | ------------------- | ---------------- |
| POST   | /users/     | Create a new user   | JSON User object |
| GET    | /users/     | Get all users       | None             |
| GET    | /users/{id} | Get a user by ID    | None             |
| PUT    | /users/{id} | Update a user by ID | JSON User object |
| DELETE | /users/{id} | Delete a user by ID | None             |

---

## Using curl

**Create a user:**

```cmd
curl -X POST "http://127.0.0.1:8000/users/" -H "Content-Type: application/json" -d "{\"id\":1,\"name\":\"Alice\",\"email\":\"alice@example.com\",\"age\":25}"
```

**Get all users:**

```cmd
curl http://127.0.0.1:8000/users/
```

**Get user by ID:**

```cmd
curl http://127.0.0.1:8000/users/1
```

**Update a user:**

```cmd
curl -X PUT "http://127.0.0.1:8000/users/1" -H "Content-Type: application/json" -d "{\"id\":1,\"name\":\"Alice Updated\",\"email\":\"alice_new@example.com\",\"age\":26}"
```

**Delete a user:**

```cmd
curl -X DELETE http://127.0.0.1:8000/users/1
```

---

## Using Swagger UI

1. Open your browser and go to:

```
http://127.0.0.1:8000/docs
```

2. Click on any endpoint (POST, GET, PUT, DELETE).
3. Click **Try it out**, fill in the JSON data if needed.
4. Click **Execute** to see the response.

---

## User Manual

1. **Starting the server:**

   * Navigate to the folder containing `main.py`
   * Run: `uvicorn main:app --reload --host 127.0.0.1 --port 8000`

2. **Creating a user:**

   * Use POST `/users/` with JSON body:

   ```json
   {
       "id": 1,
       "name": "Alice",
        "email": "alice@gmail.com",
        "age": 25
    }
   ```
