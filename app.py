from flask import Flask, render_template, session, request
from config import Config, logging
from models import db
from auth import auth_bp
from api import api_bp

app = Flask(__name__)
app.config['SECRET_KEY'] = Config.SECRET_KEY
app.register_blueprint(auth_bp)
app.register_blueprint(api_bp)

@app.route('/')
def index():
    return render_template('index.html', username=session.get('username'))

@app.route('/knives')
def knives():
    knives_list = db.get_all_products('knife')
    firearms_list = db.get_all_products('firearm')
    return render_template('knives.html', knives=knives_list, firearms=firearms_list, username=session.get('username'))

@app.route('/museum')
def museum():
    return render_template('museum.html', username=session.get('username'))

@app.route('/villages')
def villages():
    return render_template('villages.html', user=session.get('username'))
    

@app.route('/contact')
def contact():
    masters = [
        {"name": "Магомед Расулов", "phone": "+7 928 123-45-67", "village": "Харбук"},
        {"name": "Ахмед Гаджиев", "phone": "+7 988 987-65-43", "village": "Кубачи"},
        {"name": "Салман Умаров", "phone": "+7 963 555-88-22", "village": "Харбук"}
    ]
    return render_template('contact.html', masters=masters, username=session.get('username'))

@app.errorhandler(404)
def not_found(e):
    return render_template('index.html', error="Страница не найдена"), 404

def get_user_by_id(user_id):
    conn = get_db()
    c = conn.cursor()
    c.execute("SELECT id, username FROM users WHERE id = ?", (user_id,))
    user = c.fetchone()
    conn.close()
    return user

@app.route('/profile')
def profile():
    if 'username' not in session:
        flash('Войдите в аккаунт', 'danger')
        return redirect(url_for('login'))
    return render_template('profile.html', user=session.get('username'))

@app.route('/change-password', methods=['GET', 'POST'])
def change_password():
    if 'username' not in session:
        flash('Войдите в аккаунт', 'danger')
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        old_password = request.form['old_password']
        new_password = request.form['new_password']
        confirm_password = request.form['confirm_password']
        
        user = get_user(session['username'])
        if not bcrypt.check_password_hash(user[2], old_password):
            flash('Неверный текущий пароль', 'danger')
        elif new_password != confirm_password:
            flash('Новые пароли не совпадают', 'danger')
        elif len(new_password) < 4:
            flash('Пароль должен быть не менее 4 символов', 'danger')
        else:
            conn = get_db()
            c = conn.cursor()
            hashed = bcrypt.generate_password_hash(new_password).decode('utf-8')
            c.execute("UPDATE users SET password = ? WHERE username = ?", (hashed, session['username']))
            conn.commit()
            conn.close()
            flash('Пароль успешно изменён!', 'success')
            return redirect(url_for('profile'))
            
    return render_template('change_password.html', user=session.get('username'))
    
if __name__ == '__main__':
    logging.info("Запуск Harbuk Knives")
    app.run(debug=True, host='0.0.0.0', port=5000)