**FastAPI User CRUD Application - Line by Line Explanation**

---

### 1. Import Statements
```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
```
- `FastAPI` → Main class to create FastAPI app.
- `HTTPException` → Used to return HTTP errors like 404.
- `BaseModel` → Pydantic class for defining data models and validating JSON.

---

### 2. Create FastAPI App
```python
app = FastAPI()
```
- Creates the FastAPI instance. All routes are added to this object.

---

### 3. Define User Model
```python
class User(BaseModel):
    name: str
    email: str
    age: int
```
- Defines a User model with fields: `name`, `email`, `age`.
- Pydantic validates incoming JSON matches this schema.

---

### 4. In-Memory Database
```python
users = {}
next_id = 1
```
- `users` dictionary stores users: key=user_id, value=User object.
- `next_id` is used to assign unique IDs to new users.

---

### 5. Create a User
```python
@app.post("/users/")
def create_user(user: User):
    global next_id
    user_id = next_id
    users[user_id] = user
    next_id += 1
    return {"user_id": user_id, "user": user}
```
- `POST /users/` endpoint.
- Assigns a unique `user_id`.
- Stores the user in `users`.
- Returns the `user_id` and user data.

---

### 6. Get All Users
```python
@app.get("/users/")
def get_all_users():
    return users
```
- `GET /users/` endpoint.
- Returns the full dictionary of all users.

---

### 7. Get User by ID
```python
@app.get("/users/{user_id}")
def get_user(user_id: int):
    if user_id not in users:
        raise HTTPException(status_code=404, detail="User not found")
    return {"user_id": user_id, "user": users[user_id]}
```
- `GET /users/{user_id}` endpoint.
- Returns specific user if exists, otherwise raises 404.

---

### 8. Update User by ID
```python
@app.put("/users/{user_id}")
def update_user(user_id: int, updated_user: User):
    if user_id not in users:
        raise HTTPException(status_code=404, detail="User not found")
    users[user_id] = updated_user
    return {"user_id": user_id, "user": updated_user}
```
- `PUT /users/{user_id}` endpoint.
- Updates the user if exists, otherwise 404.
- Returns updated user data.

---

### 9. Delete User
```python
@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    if user_id not in users:
        raise HTTPException(status_code=404, detail="User not found")
    deleted_user = users.pop(user_id)
    return {"message": "User deleted", "user": deleted_user}
```
- `DELETE /users/{user_id}` endpoint.
- Removes user from `users` if exists, otherwise 404.
- Returns deleted user data and confirmation message.

---

### ✅ Summary of Endpoints
| Method | Endpoint | Description |
|--------|---------|-------------|
| POST   | /users/ | Create a new user |
| GET    | /users/ | Get all users |
| GET    | /users/{user_id} | Get user by ID |
| PUT    | /users/{user_id} | Update user by ID |
| DELETE | /users/{user_id} | Delete user by ID |

- Data is stored in-memory, so it is **lost on server restart**.
- FastAPI + Pydantic automatically validates JSON input.
- HTTP 404 is raised if user not found.

---

**End of Line-by-Line Explanation**

