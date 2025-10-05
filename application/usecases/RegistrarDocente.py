from domain.model.Docente import Docente
from application.dto.DocenteDTO import DocenteDTO

class RegistrarDocente:
    def __init__(self, docente_repository):
        self.docente_repository = docente_repository

    def ejecutar(self, data):
        docente = Docente(
            id=data.get("id"),
            nombre=data.get("nombre"),
            dni=data.get("dni"),
            categoria=data.get("categoria"),
            tipo_contrato=data.get("tipo_contrato"),
            estado=data.get("estado", "activo"),
            fecha_contratacion=data.get("fecha_contratacion")
        )
        self.docente_repository.guardar(docente)
        return DocenteDTO.from_entity(docente)
