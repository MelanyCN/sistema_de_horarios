from application.dto.AsignacionDTO import AsignacionDTO

class AsignarCursoADocente:
    def __init__(self, asignacion_service, validacion_service, asignacion_repository):
        self.asignacion_service = asignacion_service
        self.validacion_service = validacion_service
        self.asignacion_repository = asignacion_repository

    def ejecutar(self, docente, curso, periodo):
        self.validacion_service.validar_carga_docente(docente, curso.total_horas())
        asignacion = self.asignacion_service.crear_asignacion(docente, curso, periodo)
        self.asignacion_repository.guardar(asignacion)
        return AsignacionDTO.from_entity(asignacion)
