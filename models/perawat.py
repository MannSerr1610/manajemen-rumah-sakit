from models.base import BaseEntity

class Perawat(BaseEntity):
    def __init__(self, nama, shift, status="Bertugas"):
        super().__init__(nama, status)
        self.shift = shift
