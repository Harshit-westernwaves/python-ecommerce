from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from models import db, User
import re

auth = Blueprint('auth', __name__)

def is_password_strong(password):
    if len(password) < 8:
        return False
    if not re.search(r"[a-z]", password):
        return False
    if not re.search(r"[A-Z]", password):
        return False
    if not re.search(r"[0-9]", password):
        return False
    return True

@auth.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        user = User.query.filter_by(email=email).first()
        if user and check_password_hash(user.password_hash, password):
            login_user(user)
            if user.role == 'admin':
                return redirect(url_for('admin.dashboard'))
            return redirect(url_for('customer.home'))
        else:
            flash('Invalid email or password.', 'error')
            
    return render_template('auth/login.html')

@auth.route('/sign-up', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        email = request.form.get('email')
        phone = request.form.get('phone')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        
        # Validations
        if password != confirm_password:
            flash('Passwords do not match.', 'error')
            return redirect(url_for('auth.signup'))
            
        if not is_password_strong(password):
            flash('Password must be at least 8 characters long and contain uppercase, lowercase, and a number.', 'error')
            return redirect(url_for('auth.signup'))
            
        user_exists = User.query.filter((User.email == email) | (User.phone_number == phone)).first()
        if user_exists:
            flash('Email or Phone number already registered.', 'error')
            return redirect(url_for('auth.signup'))
            
        # Create new user
        new_user = User(
            email=email,
            phone_number=phone,
            password_hash=generate_password_hash(password),
            role='customer'
        )
        
        db.session.add(new_user)
        db.session.commit()
        
        flash('Account created successfully! Please login.', 'success')
        return redirect(url_for('auth.login'))
        
    return render_template('auth/signup.html')

@auth.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('auth.login'))
