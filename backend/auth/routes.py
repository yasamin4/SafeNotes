from flask import Blueprint, request, render_template, redirect, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
from backend.database.db import get_db

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/')
def login_page():
    return render_template('index.html')

@auth_bp.route('/register', methods=['GET', 'POST'])
def register_page():
    if request.method == 'POST':
        username = request.form['username'].strip()
        password = request.form['password'].strip()
        if not username or not password:
            flash("Username and password are required.")
            return render_template('register.html')
        hashed_password = generate_password_hash(password)
        db = get_db()
        cursor = db.cursor()
        try:
            cursor.execute(
                "INSERT INTO users (username, password) VALUES (?, ?)",
                (username, hashed_password)
            )
            db.commit()
            flash("Registration successful. Please log in.")
            return redirect('/')
        except Exception as e:
            print("REGISTER ERROR:", e)
            flash("Username already exists.")
            return render_template('register.html')
    return render_template('register.html')

@auth_bp.route('/login', methods=['POST'])
def login():
    username = request.form['username'].strip()
    password = request.form['password'].strip()
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
    user = cursor.fetchone()
    print("LOGIN USER:", user)
    print("USERNAME ENTERED:", username)
    if user:
        print("HASH IN DB:", user["password"])
        print("PASSWORD CHECK:", check_password_hash(user["password"], password))
    if user and check_password_hash(user["password"], password):
        session.clear()
        session['user_id'] = user['id']
        print("LOGIN SUCCESS")
        return redirect('/dashboard')
    print("LOGIN FAILED")
    flash("Invalid username or password.")
    return redirect('/')

@auth_bp.route('/logout')
def logout():
    session.clear()
    return redirect('/')