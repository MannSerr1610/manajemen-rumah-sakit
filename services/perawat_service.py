from models.perawat import Perawat
from repositories.perawat_repo import PerawatRepository

class PerawatService:
    def __init__(self):
        self.repo = PerawatRepository()

    def tambah(self):
        perawat = Perawat(
            input("Nama Perawat: "),
            input("Shift (Pagi/Sore/Malam): ")
        )
        self.repo.tambah(perawat)

    def tampilkan(self):
        for p in self.repo.ambil_semua():
            print(f"ID:{p[0]} | {p[1]} | Shift:{p[2]} | Status:{p[3]}")

    def update_status(self):
        self.tampilkan()
        self.repo.update_status(
            int(input("ID Perawat: ")),
            input("Status baru: ")
        )
