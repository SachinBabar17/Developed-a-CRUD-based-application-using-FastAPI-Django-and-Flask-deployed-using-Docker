from flask import Flask, request, jsonify, render_template_string
from flask_sqlalchemy import SQLAlchemy
from flasgger import Swagger

app = Flask(__name__)

# ---------------- CONFIG ----------------
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SWAGGER'] = {
    'title': 'Flask Users API',
    'uiversion': 3
}

# ---------------- INIT ----------------
db = SQLAlchemy(app)
swagger = Swagger(app)

# ---------------- DATABASE MODEL ----------------
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    age = db.Column(db.Integer, nullable=False)

# Create DB tables
with app.app_context():
    db.create_all()

# ---------------- HTML UI ----------------
HTML_PAGE = """
<!DOCTYPE html>
<html>
<head><title>User Management</title></head>
<body>
<h2>Create User</h2>
<form method="post" action="/add-user">
  Name: <input type="text" name="name" required><br><br>
  Email: <input type="email" name="email" required><br><br>
  Age: <input type="number" name="age" required><br><br>
  <button type="submit">Create</button>
</form>

<hr>
<h2>All Users</h2>
<table border="1">
<tr><th>ID</th><th>Name</th><th>Email</th><th>Age</th><th>Actions</th></tr>
{% for u in users %}
<tr>
<td>{{u.id}}</td>
<td>{{u.name}}</td>
<td>{{u.email}}</td>
<td>{{u.age}}</td>
<td>
  <a href="/edit/{{u.id}}">Edit</a> |
  <a href="/delete/{{u.id}}">Delete</a>
</td>
</tr>
{% endfor %}
</table>

<br>
<a href="/users">JSON List</a> | <a href="/apidocs">Swagger UI</a>
</body>
</html>
"""

@app.route('/')
def home():
    users = User.query.all()
    return render_template_string(HTML_PAGE, users=users)

@app.route('/add-user', methods=['POST'])
def add_user_form():
    user = User(
        name=request.form['name'],
        email=request.form['email'],
        age=int(request.form['age'])
    )
    db.session.add(user)
    db.session.commit()
    return "User created successfully! <a href='/'>Back</a>"

@app.route('/edit/<int:user_id>', methods=['GET', 'POST'])
def edit_user_form(user_id):
    user = User.query.get_or_404(user_id)
    if request.method == 'POST':
        user.name = request.form['name']
        user.email = request.form['email']
        user.age = int(request.form['age'])
        db.session.commit()
        return "User updated! <a href='/'>Back</a>"

    return render_template_string("""
    <h2>Edit User</h2>
    <form method="post">
      Name: <input name="name" value="{{u.name}}"><br><br>
      Email: <input name="email" value="{{u.email}}"><br><br>
      Age: <input name="age" value="{{u.age}}"><br><br>
      <button type="submit">Update</button>
    </form>
    """, u=user)

@app.route('/delete/<int:user_id>')
def delete_user_form(user_id):
    user = User.query.get_or_404(user_id)
    db.session.delete(user)
    db.session.commit()
    return "User deleted! <a href='/'>Back</a>"

# ---------------- API ENDPOINTS ----------------
@app.route('/users', methods=['GET'])
def list_users():
    users = User.query.all()
    return jsonify([
        {'id': u.id, 'name': u.name, 'email': u.email, 'age': u.age}
        for u in users
    ])

@app.route('/users/<int:user_id>', methods=['GET'])
def read_user(user_id):
    u = User.query.get_or_404(user_id)
    return jsonify({'id': u.id, 'name': u.name, 'email': u.email, 'age': u.age})

@app.route('/users', methods=['POST'])
def create_user():
    data = request.json
    u = User(name=data['name'], email=data['email'], age=data['age'])
    db.session.add(u)
    db.session.commit()
    return jsonify({'message': 'User created', 'id': u.id}), 201

@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    u = User.query.get_or_404(user_id)
    data = request.json
    u.name = data['name']
    u.email = data['email']
    u.age = data['age']
    db.session.commit()
    return jsonify({'message': 'User updated'})

@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    u = User.query.get_or_404(user_id)
    db.session.delete(u)
    db.session.commit()
    return jsonify({'message': 'User deleted'})

# ---------------- RUN ----------------
if __name__ == '__main__':
    app.run(debug=True)
