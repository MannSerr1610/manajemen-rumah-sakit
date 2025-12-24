from core.database import get_connection

class PerawatRepository:
    def __init__(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
        CREATE TABLE IF NOT EXISTS perawat (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nama TEXT,
            shift TEXT,
            status TEXT
        )
        """)
        conn.commit()
        conn.close()

    def tambah(self, perawat):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO perawat VALUES (NULL, ?, ?, ?)",
            (perawat.nama, perawat.shift, perawat.status)
        )
        conn.commit()
        conn.close()

    def ambil_semua(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM perawat")
        data = cur.fetchall()
        conn.close()
        return data

    def update_status(self, entity_id, status):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("UPDATE perawat SET status=? WHERE id=?", (status, entity_id))
        conn.commit()
        conn.close()
