class User:
    def __init__(self, username, password, role, pasien_id=None):
        self.username = username
        self.password = password
        self.role = role
        self.pasien_id = pasien_id
