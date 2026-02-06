# Flask CRUD Users API

This is a complete **Flask CRUD application** to manage users. It allows you to **Create, Read, Update, and Delete (CRUD)** users with in-memory storage. You can test the API using **Postman**, **curl commands**, or a browser.

---

## Table of Contents

1. [Dependencies](#dependencies)
2. [Installation](#installation)
3. [Running the Application](#running-the-application)
4. [API Endpoints](#api-endpoints)
5. [Using curl](#using-curl)
6. [User Manual](#user-manual)

---

## Dependencies

The following Python packages are required:

- Python 3.8+
- Flask
- Flask-RESTful (optional, if using Flask-RESTful)

Install Flask using pip:

```bash
pip install flask
```

---

## Installation

1. Create a project folder, for example:

```bash
C:\Users\YourName\Desktop\Flask_CRUD
```

2. Create `app.py` with the following code:

```python
from flask import Flask, request, jsonify, abort

app = Flask(__name__)

# In-memory "database"
users = {}
next_id = 1

# Create user
@app.route('/users/', methods=['POST'])
def create_user():
    global next_id
    data = request.get_json()
    user_id = next_id
    users[user_id] = data
    next_id += 1
    return jsonify({'user_id': user_id, 'user': data}), 201

# Get all users
@app.route('/users/', methods=['GET'])
def get_all_users():
    return jsonify(users)

# Get single user
@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    if user_id not in users:
        abort(404, description="User not found")
    return jsonify({'user_id': user_id, 'user': users[user_id]})

# Update user
@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    if user_id not in users:
        abort(404, description="User not found")
    data = request.get_json()
    users[user_id] = data
    return jsonify({'user_id': user_id, 'user': data})

# Delete user
@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    if user_id not in users:
        abort(404, description="User not found")
    deleted_user = users.pop(user_id)
    return jsonify({'message': 'User deleted', 'user': deleted_user})

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)
```

---

## Running the Application

1. Open CMD in your project folder:

```cmd
cd C:\Users\YourName\Desktop\Flask_CRUD
```

2. Run the application:

```cmd
python app.py
```

3. Server will start at:

```
http://127.0.0.1:5000
```

4. Test endpoints using **Postman**, **curl**, or browser.

---

## API Endpoints

| Method | Endpoint         | Description                      | Request Body       |
|--------|-----------------|----------------------------------|------------------|
| POST   | /users/         | Create a new user                | JSON object       |
| GET    | /users/         | Get all users                    | None             |
| GET    | /users/{id}     | Get user by ID                   | None             |
| PUT    | /users/{id}     | Update a user by ID              | JSON object       |
| DELETE | /users/{id}     | Delete a user by ID              | None             |

---

## Using curl

**Create a user:**
```cmd
curl -X POST http://127.0.0.1:5000/users/ -H "Content-Type: application/json" -d "{\"name\":\"Alice\",\"email\":\"alice@example.com\",\"age\":25}"
```

**Get all users:**
```cmd
curl http://127.0.0.1:5000/users/
```

**Get single user:**
```cmd
curl http://127.0.0.1:5000/users/1
```

**Update a user:**
```cmd
curl -X PUT http://127.0.0.1:5000/users/1 -H "Content-Type: application/json" -d "{\"name\":\"Alice Updated\",\"email\":\"alice_new@example.com\",\"age\":26}"
```

**Delete a user:**
```cmd
curl -X DELETE http://127.0.0.1:5000/users/1
```

---

## User Manual

1. **Start server:** Run `python app.py` in your project folder.
2. **Create users:** POST `/users/` with JSON body.
3. **Read all users:** GET `/users/`
4. **Read single user:** GET `/users/{id}`
5. **Update user:** PUT `/users/{id}` with JSON body.
6. **Delete user:** DELETE `/users/{id}`
7. **Test endpoints:** Use Postman, curl, or browser.

**Note:** This app uses **in-memory storage**; data is lost when server restarts. For production, use a database like SQLite or PostgreSQL.

