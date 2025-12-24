from models.dokter import Dokter
from repositories.dokter_repo import DokterRepository

class DokterService:
    def __init__(self):
        self.repo = DokterRepository()

    def tambah(self):
        dokter = Dokter(
            input("Nama Dokter: "),
            input("Spesialis: ")
        )
        self.repo.tambah(dokter)

    def tampilkan(self):
        for d in self.repo.ambil_semua():
            print(f"ID:{d[0]} | Dr. {d[1]} | {d[2]} | Status:{d[3]}")

    def update_status(self):
        self.tampilkan()
        self.repo.update_status(
            int(input("ID Dokter: ")),
            input("Status baru: ")
        )
