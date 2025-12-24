from core.database import get_connection

class PasienRepository:
    def __init__(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
        CREATE TABLE IF NOT EXISTS pasien (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nama TEXT,
            penyakit TEXT,
            obat TEXT,
            status TEXT
        )
        """)
        conn.commit()
        conn.close()

    def tambah(self, pasien):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO pasien VALUES (NULL, ?, ?, ?, ?)",
            (pasien.nama, pasien.penyakit, pasien.obat, pasien.status)
        )
        conn.commit()
        conn.close()

    def ambil_semua(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM pasien")
        data = cur.fetchall()
        conn.close()
        return data

    def update_status(self, entity_id, status):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("UPDATE pasien SET status=? WHERE id=?", (status, entity_id))
        conn.commit()
        conn.close()

    def ambil_satu(self, pasien_id):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM pasien WHERE id=?", (pasien_id,))
        data = cur.fetchone()
        conn.close()
        return data
    
    def hapus(self, pasien_id):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("DELETE FROM pasien WHERE id=?", (pasien_id,))
        conn.commit()
        conn.close()


