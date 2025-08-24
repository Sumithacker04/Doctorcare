from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)

# Database connect
def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

# Home page (HTML render)
@app.route('/')
def home():
    return render_template('index.html')

# Get all users
@app.route('/api/users', methods=['GET'])
def get_users():
    conn = get_db_connection()
    users = conn.execute('SELECT * FROM users').fetchall()
    conn.close()
    return jsonify([dict(u) for u in users])

# Add user
@app.route('/api/users', methods=['POST'])
def add_user():
    data = request.json
    name = data['name']
    conn = get_db_connection()
    conn.execute('INSERT INTO users (name) VALUES (?)', (name,))
    conn.commit()
    conn.close()
    return jsonify({"message": "User added!"}), 201

if __name__ == '__main__':
    app.run(debug=True)
