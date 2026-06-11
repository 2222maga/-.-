from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from models import db
from flask_bcrypt import Bcrypt
import logging

auth_bp = Blueprint('auth', __name__)
bcrypt = Bcrypt()

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if db.add_user(username, password):
            logging.info(f"Новый пользователь: {username}")
            flash('Регистрация успешна! Войдите.', 'success')
            return redirect(url_for('auth.login'))
        flash('Имя уже занято', 'danger')
    return render_template('register.html')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = db.get_user(username)
        if user and bcrypt.check_password_hash(user[2], password):
            session['user_id'] = user[0]
            session['username'] = username
            logging.info(f"Вход: {username}")
            flash('Добро пожаловать!', 'success')
            return redirect(url_for('index'))
        flash('Неверные данные', 'danger')
    return render_template('login.html')

@auth_bp.route('/logout')
def logout():
    session.clear()
    flash('Вы вышли', 'info')
    return redirect(url_for('index'))