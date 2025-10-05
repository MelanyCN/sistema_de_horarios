from abc import ABC, abstractmethod

class CursoRepository(ABC):
    @abstractmethod
    def guardar(self, curso):
        pass

    @abstractmethod
    def obtener_por_id(self, id):
        pass

    @abstractmethod
    def listar_por_turno(self, turno):
        pass
