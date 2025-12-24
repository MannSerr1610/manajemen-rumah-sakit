from core.database import get_connection

class DokterRepository:
    def __init__(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
        CREATE TABLE IF NOT EXISTS dokter (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nama TEXT,
            spesialis TEXT,
            status TEXT
        )
        """)
        conn.commit()
        conn.close()

    def tambah(self, dokter):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO dokter VALUES (NULL, ?, ?, ?)",
            (dokter.nama, dokter.spesialis, dokter.status)
        )
        conn.commit()
        conn.close()

    def ambil_semua(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM dokter")
        data = cur.fetchall()
        conn.close()
        return data

    def update_status(self, entity_id, status):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("UPDATE dokter SET status=? WHERE id=?", (status, entity_id))
        conn.commit()
        conn.close()
