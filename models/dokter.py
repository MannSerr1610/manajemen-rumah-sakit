from models.base import BaseEntity

class Dokter(BaseEntity):
    def __init__(self, nama, spesialis, status="Aktif"):
        super().__init__(nama, status)
        self.spesialis = spesialis
