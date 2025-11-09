# vulnerable_app.py
from flask import Flask, request, render_template_string, redirect
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect('users.db')
    return conn

@app.route('/')
def index():
    return "Welcome to vulnerable app!"

# Login endpoint (vulnerable to SQL injection)
@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        conn = get_db()
        cur = conn.cursor()
        query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
        cur.execute(query)
        user = cur.fetchone()
        if user:
            return "Logged in!"
        else:
            return "Invalid credentials"
    return '''
        <form method="post">
            Username: <input name="username"><br>
            Password: <input name="password" type="password"><br>
            <input type="submit" value="Login">
        </form>
    '''

# Simple search (reflected XSS risk)
@app.route('/search')
def search():
    q = request.args.get('q','')
    return render_template_string(f"<h1>Search results for: {q}</h1>")

if __name__ == '__main__':
    # init DB (for demo)
    conn = get_db()
    cur = conn.cursor()
    cur.execute('CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)')
    cur.execute("INSERT OR IGNORE INTO users (id, username, password) VALUES (1, 'admin', 'admin123')")
    conn.commit()
    app.run(debug=True)
