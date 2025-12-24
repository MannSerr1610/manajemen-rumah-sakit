from abc import ABC, abstractmethod

class BaseRepository(ABC):
    @abstractmethod
    def tambah(self, entity): pass

    @abstractmethod
    def ambil_semua(self): pass

    @abstractmethod
    def update_status(self, entity_id, status): pass
