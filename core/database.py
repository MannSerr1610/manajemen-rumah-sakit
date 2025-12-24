import sqlite3
import os

DB_PATH = "database/rumah_sakit.db"
os.makedirs("database", exist_ok=True)

def get_connection():
    return sqlite3.connect(DB_PATH)
