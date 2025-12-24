from models.user import User
from repositories.user_repo import UserRepository

class AuthService:
    def __init__(self, user_repo: UserRepository):
        self.repo = user_repo

    def buat_admin_default(self):
        admin = self.repo.cek_username("admin")
        if admin is None:
            self.repo.tambah(User("admin", "admin123", "admin", None))

    def login(self):
        print("\n===================================")
        print("  SELAMAT DATANG DI RS. TURING")
        print("  Sistem Informasi Rumah Sakit")
        print("===================================")
        print("Silakan login untuk melanjutkan\n")

        username = input("Username: ")
        password = input("Password: ")

        user = self.repo.login(username, password)
        if not user:
            print("\n❌ Login gagal. Username atau password salah.")
            return None

        print(f"\n✅ Login berhasil. Selamat datang, {username}!")

        return {
            "id": user[0],
            "username": user[1],
            "role": user[3],
            "pasien_id": user[4]
        }

    # ================= Buat Akun Pasien =================
    def buat_user_pasien(self, pasien_id):
        print("\n--- Buat Akun Login Pasien ---")
        username = input("Username pasien: ")
        password = input("Password pasien: ")
        # buat object user pasien
        user = User(username, password, "pasien", pasien_id)
        self.repo.tambah(user)
        print(f"✅ Akun pasien '{username}' berhasil dibuat")
