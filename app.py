from flask import Flask, request, jsonify, render_template, redirect, url_for, session
from flask_cors import CORS
import os


app = Flask(__name__)
app.secret_key = os.urandom(24)
CORS(app, supports_credentials=True)

students = []

# Simple user for demonstration
USER = {
    'username': 'admin',
    'password': 'password123'
}


# Login route
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        data = request.form
        username = data.get('username')
        password = data.get('password')
        if username == USER['username'] and password == USER['password']:
            session['user'] = username
            return redirect(url_for('dashboard'))
        return render_template('login.html', error='Invalid credentials')
    return render_template('login.html')

# Logout route
@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('login'))

# Dashboard route (protected)
@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template('dashboard.html', students=students)

@app.route('/students', methods=['GET'])
def get_students():
    return jsonify(students)

@app.route('/students', methods=['POST'])
def add_student():
    data = request.get_json()
    name = data.get('name')
    age = data.get('age')
    grade = data.get('grade')
    if name and age and grade:
        student = {'name': name, 'age': age, 'grade': grade}
        students.append(student)
        return jsonify({'message': 'Student added', 'student': student}), 201
    return jsonify({'error': 'Invalid data'}), 400

if __name__ == '__main__':
    from flask import render_template_string
    # Provide fallback templates if not found
    @app.route('/login.html')
    def login_template():
        return render_template_string('<form method="post"><input name="username" placeholder="Username"><input name="password" type="password" placeholder="Password"><button type="submit">Login</button>{% if error %}<p style="color:red">{{ error }}</p>{% endif %}</form>')
    @app.route('/dashboard.html')
    def dashboard_template():
        return render_template_string('<h1>Dashboard</h1><p>Welcome, {{ session["user"] }}!</p><a href="/logout">Logout</a><h2>Students</h2><ul>{% for s in students %}<li>{{ s.name }} (Age: {{ s.age }}, Grade: {{ s.grade }})</li>{% endfor %}</ul>')
    app.run(debug=True)
