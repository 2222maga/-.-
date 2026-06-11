import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[logging.FileHandler('app.log'), logging.StreamHandler()]
)

class Config:
    SECRET_KEY = 'harbuk_secret_key_2025'
    DATABASE = 'database.db'
