from flask import Blueprint, render_template, request, redirect, session, url_for, flash
from .mongo import mongo

auth = Blueprint('auth', __name__)

@auth.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        user = mongo.db.users.find_one({'username': username})

        if user and user['password'] == password:
            session['username'] = username  # Store username in session
            next_page = request.args.get('next')  # Get the next page
            return redirect(next_page or url_for('main.index'))  # Redirect to next or index
        else:
            flash('Login failed. Please check your username or password.')
    
    return render_template('login.html')

@auth.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')

        if mongo.db.users.find_one({'username': username}):
            flash('Username already exists. Please choose a different one.')
        else:
            mongo.db.users.insert_one({'username': username, 'email': email, 'password': password})
            flash('Registration successful! You can now log in.')
            return redirect(url_for('auth.login'))
    
    return render_template('register.html')

@auth.route('/logout')
def logout():
    session.pop('username', None)  # Remove username from session
    return redirect(url_for('main.index'))
