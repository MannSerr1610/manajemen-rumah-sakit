from models.user import User

class AuthService:
    def __init__(self, user_repo):
        self.user_repo = user_repo

    def buat_admin_default(self):
        admin = self.user_repo.cari_username("admin")
        if admin is None:
            self.user_repo.tambah(
                User("admin", "admin123", "admin")
            )

    def buat_user_pasien(self, pasien_id):
        username = input("Username pasien: ")
        password = input("Password pasien: ")

        user = User(username, password, "pasien", pasien_id)
        self.user_repo.tambah(user)

        print("Akun pasien berhasil dibuat")
