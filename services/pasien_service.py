from models.pasien import Pasien
from repositories.pasien_repo import PasienRepository

class PasienService:
    def __init__(self):
        self.repo = PasienRepository()

    def tambah(self):
        pasien = Pasien(
            input("Nama Pasien: "),
            input("Penyakit: "),
            input("Obat: ")
        )
        self.repo.tambah(pasien)

    def tampilkan(self):
        for p in self.repo.ambil_semua():
            print(f"ID:{p[0]} | {p[1]} | {p[2]} | {p[3]} | Status:{p[4]}")

    def update_status(self):
        self.tampilkan()
        self.repo.update_status(
            int(input("ID Pasien: ")),
            input("Status baru: ")
        )
    
    def lihat_data(self, pasien_id):
        pasien = self.repo.ambil_satu(pasien_id)
        if pasien:
            print(f"\n=== DATA DIRI ===")
            print(f"Nama     : {pasien[1]}")
            print(f"Penyakit : {pasien[2]}")
            print(f"Obat     : {pasien[3]}")
            print(f"Status   : {pasien[4]}")
        else:
            print("Data pasien tidak ditemukan.")

    def hapus(self):
        self.tampilkan()
        pasien_id = input("Masukkan ID pasien yang akan dihapus: ")
        self.repo.hapus(pasien_id)
        print("✅ Pasien berhasil dihapus")


