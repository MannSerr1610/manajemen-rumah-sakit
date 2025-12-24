from models.base import BaseEntity

class Pasien(BaseEntity):
    def __init__(self, nama, penyakit, obat, status="Dirawat"):
        super().__init__(nama, status)
        self.penyakit = penyakit
        self.obat = obat
