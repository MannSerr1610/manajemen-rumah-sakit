from repositories.user_repo import UserRepository
from services.auth_service import AuthService
from services.pasien_service import PasienService
from services.dokter_service import DokterService
from services.perawat_service import PerawatService

# ================= MENU =================
def menu_admin():
    print("\n=== MENU ADMIN ===")
    print("1. Kelola Pasien")
    print("2. Kelola Dokter")
    print("3. Kelola Perawat")
    print("4. Ganti Password")
    print("5. Logout")
    return input("Pilih menu: ")

def menu_pasien(user):
    print(f"\n=== MENU PASIEN ({user['username']}) ===")
    print("1. Lihat Data Diri")
    print("2. Ganti Password")
    print("3. Logout")
    return input("Pilih menu: ")

# ================= KELOLA =================
def menu_kelola_pasien(auth_service):
    service = PasienService()
    while True:
        print("\n=== KELOLA PASIEN ===")
        print("1. Tambah Pasien & Buat Akun")
        print("2. Lihat Semua Pasien")
        print("3. Update Status Pasien")
        print("4. Hapus Pasien")
        print("0. Kembali")
        pilih = input("Pilih: ")

        if pilih == "1":
            service.tambah()
            # ambil pasien terakhir
            pasien_list = service.repo.ambil_semua()
            pasien_terbaru = pasien_list[-1]
            pasien_id = pasien_terbaru[0]
            print(f"Tambahkan akun login untuk pasien {pasien_terbaru[1]}")
            auth_service.buat_user_pasien(pasien_id)
        elif pilih == "2":
            service.tampilkan()
        elif pilih == "3":
            service.update_status()
        elif pilih == "4":
            service.hapus()
        elif pilih == "0":
            break
        else:
            print("Pilihan tidak valid")

def menu_kelola_dokter():
    service = DokterService()
    while True:
        print("\n=== KELOLA DOKTER ===")
        print("1. Tambah Dokter")
        print("2. Lihat Semua Dokter")
        print("3. Update Status Dokter")
        print("0. Kembali")
        pilih = input("Pilih: ")
        if pilih == "1":
            service.tambah()
        elif pilih == "2":
            service.tampilkan()
        elif pilih == "3":
            service.update_status()
        elif pilih == "0":
            break
        else:
            print("Pilihan tidak valid")

def menu_kelola_perawat():
    service = PerawatService()
    while True:
        print("\n=== KELOLA PERAWAT ===")
        print("1. Tambah Perawat")
        print("2. Lihat Semua Perawat")
        print("3. Update Status Perawat")
        print("0. Kembali")
        pilih = input("Pilih: ")
        if pilih == "1":
            service.tambah()
        elif pilih == "2":
            service.tampilkan()
        elif pilih == "3":
            service.update_status()
        elif pilih == "0":
            break
        else:
            print("Pilihan tidak valid")

# ================= MAIN =================
def main():
    user_repo = UserRepository()
    auth_service = AuthService(user_repo)
    auth_service.buat_admin_default()

    while True:
        user = auth_service.login()
        if not user:
            continue

        if user["role"] == "admin":
            while True:
                pilih = menu_admin()
                if pilih == "1":
                    menu_kelola_pasien(auth_service)
                elif pilih == "2":
                    menu_kelola_dokter()
                elif pilih == "3":
                    menu_kelola_perawat()
                elif pilih == "4":
                    auth_service.ganti_password(user["id"])
                elif pilih == "5":
                    print("Logout admin")
                    break
                else:
                    print("Pilihan tidak valid")

        elif user["role"] == "pasien":
            while True:
                pilih = menu_pasien(user)
                if pilih == "1":
                    print(f"\n=== DATA DIRI ===\nUsername: {user['username']}\nID Pasien: {user['pasien_id']}")
                elif pilih == "2":
                    auth_service.ganti_password(user["id"])
                elif pilih == "3":
                    print("Logout pasien")
                    break
                else:
                    print("Pilihan tidak valid")

if __name__ == "__main__":
    main()
