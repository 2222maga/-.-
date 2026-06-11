import sqlite3
from config import Config

class Database:
    def __init__(self):
        self.conn = sqlite3.connect(Config.DATABASE, check_same_thread=False)
        self.cursor = self.conn.cursor()
        self.init_db()

    def init_db(self):
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL
            )
        ''')
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                category TEXT NOT NULL,
                master TEXT NOT NULL,
                price INTEGER,
                description TEXT
            )
        ''')
        self.conn.commit()
        self.add_sample_products()

    def add_sample_products(self):
        self.cursor.execute("SELECT COUNT(*) FROM products")
        if self.cursor.fetchone()[0] == 0:
            samples = [
                ("Харбукский нож Кавказ", "knife", "Магомед Расулов", 4500, "Клинок из булата"),
                ("Кинжал Базлай", "knife", "Ахмед Гаджиев", 12000, "Дамасская сталь"),
                ("Ружьё кремнёвое", "firearm", "Раритетный фонд", 55000, "Французское ружьё"),
                ("Пистоль Кубачи", "firearm", "Уста Гасан", 32000, "Инкрустировано костью"),
                ("Шашка казачья", "knife", "Салман Умаров", 18000, "Клинок c елманью")
            ]
            for p in samples:
                self.cursor.execute(
                    "INSERT INTO products (name, category, master, price, description) VALUES (?, ?, ?, ?, ?)",
                    (p[0], p[1], p[2], p[3], p[4])
                )
            self.conn.commit()

    def get_all_products(self, category=None):
        if category:
            self.cursor.execute("SELECT * FROM products WHERE category = ?", (category,))
        else:
            self.cursor.execute("SELECT * FROM products")
        return self.cursor.fetchall()

    def add_user(self, username, password):
        from flask_bcrypt import Bcrypt
        bcrypt = Bcrypt()
        hashed = bcrypt.generate_password_hash(password).decode('utf-8')
        try:
            self.cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, hashed))
            self.conn.commit()
            return True
        except:
            return False

    def get_user(self, username):
        self.cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
        return self.cursor.fetchone()

    def close(self):
        self.conn.close()

db = Database()