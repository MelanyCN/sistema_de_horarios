from abc import ABC, abstractmethod

class DocenteRepository(ABC):
    @abstractmethod
    def guardar(self, docente):
        pass

    @abstractmethod
    def obtener_por_id(self, id):
        pass

    @abstractmethod
    def listar_todos(self):
        pass
