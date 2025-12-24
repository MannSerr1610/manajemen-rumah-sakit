from core.database import get_connection

class UserRepository:
    def __init__(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password TEXT,
            role TEXT,
            pasien_id INTEGER
        )
        """)
        conn.commit()
        conn.close()

    def tambah(self, user):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO users VALUES (NULL, ?, ?, ?, ?)",
            (user.username, user.password, user.role, user.pasien_id)
        )
        conn.commit()
        conn.close()

    def login(self, username, password):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (username, password)
        )
        user = cur.fetchone()
        conn.close()
        return user

    def cek_username(self, username):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT id FROM users WHERE username=?", (username,))
        data = cur.fetchone()
        conn.close()
        return data

    def cek_id_dan_password(self, user_id, password):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT id FROM users WHERE id=? AND password=?", (user_id, password))
        data = cur.fetchone()
        conn.close()
        return data

    def update_password(self, user_id, password_baru):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("UPDATE users SET password=? WHERE id=?", (password_baru, user_id))
        conn.commit()
        conn.close()
