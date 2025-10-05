from domain.repository.DocenteRepository import DocenteRepository
from domain.model.Docente import Docente

class DocenteRepositoryImpl(DocenteRepository):
    def __init__(self):
        self._data = {}

    def guardar(self, docente: Docente):
        self._data[docente.id] = docente

    def obtener_por_id(self, id):
        return self._data.get(id)

    def listar_todos(self):
        return list(self._data.values())
