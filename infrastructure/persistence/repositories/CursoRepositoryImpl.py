from domain.repository.CursoRepository import CursoRepository
from domain.model.Curso import Curso

class CursoRepositoryImpl(CursoRepository):
    def __init__(self):
        self._data = {}

    def guardar(self, curso: Curso):
        self._data[curso.id] = curso

    def obtener_por_id(self, id):
        return self._data.get(id)

    def listar_por_turno(self, turno):
        return [c for c in self._data.values() if c.turno == turno]
