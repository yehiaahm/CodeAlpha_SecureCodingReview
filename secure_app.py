# secure_app.py
from flask import Flask, request, render_template, redirect, url_for, flash, session
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash
from markupsafe import escape
import os

app = Flask(__name__)
# In production move secret to environment variable. Here we set a default for demo.
app.secret_key = os.environ.get('FLASK_SECRET_KEY', 'change_this_to_a_random_value')

def get_db():
    conn = sqlite3.connect('users.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    return "Welcome to secure app!"

# Use parameterized queries and hashed passwords
@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username','').strip()
        password = request.form.get('password','')
        if not username or not password:
            flash("Fill username and password")
            return redirect(url_for('login'))

        conn = get_db()
        cur = conn.cursor()
        cur.execute("SELECT * FROM users WHERE username = ?", (username,))
        user = cur.fetchone()
        if user and check_password_hash(user['password'], password):
            session['user'] = username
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

# Safe rendering using escaping
@app.route('/search')
def search():
    q = request.args.get('q','')
    safe_q = escape(q)
    return render_template('search_results.html', q=safe_q)

if __name__ == '__main__':
    # init DB securely (hash the password)
    conn = get_db()
    cur = conn.cursor()
    cur.execute('CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)')
    # insert hashed password
    try:
        cur.execute("SELECT * FROM users WHERE id = 1")
        if not cur.fetchone():
            hashed = generate_password_hash('admin123')
            cur.execute("INSERT INTO users (id, username, password) VALUES (1, 'admin', ?)", (hashed,))
            conn.commit()
    except Exception as e:
        print('DB init error:', e)
    # Do not run with debug=True in production
    app.run(debug=False)
