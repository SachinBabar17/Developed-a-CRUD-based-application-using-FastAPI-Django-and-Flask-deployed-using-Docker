from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# User model
class User(BaseModel):
    name: str
    email: str
    age: int

# In-memory "database"
users = {}
next_id = 1

# Create a user
@app.post("/users/")
def create_user(user: User):
    global next_id
    user_id = next_id
    users[user_id] = user
    next_id += 1
    return {"user_id": user_id, "user": user}

# Get all users
# users = []
@app.get("/users/")
def get_all_users():
    # User("babar","babar@gmail.com",25)
    # user = {"name":"babar", "email":"babar@gmail.com", "age":25}
    # users.append(user)
    return users

# Get a single user by ID
@app.get("/users/{user_id}")
def get_user(user_id: int):
    if user_id not in users:
        raise HTTPException(status_code=404, detail="User not found")
    return {"user_id": user_id, "user": users[user_id]}

# Update a user by ID
@app.put("/users/{user_id}")
def update_user(user_id: int, updated_user: User):
    if user_id not in users:
        raise HTTPException(status_code=404, detail="User not found")
    users[user_id] = updated_user
    return {"user_id": user_id, "user": updated_user}

# Delete a user
@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    if user_id not in users:
        raise HTTPException(status_code=404, detail="User not found")
    deleted_user = users.pop(user_id)
    return {"message": "User deleted", "user": deleted_user}
