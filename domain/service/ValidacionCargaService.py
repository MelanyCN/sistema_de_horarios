class ValidacionCargaService:
    def __init__(self, asignacion_repository):
        self.asignacion_repository = asignacion_repository

    def validar_carga_docente(self, docente, nuevas_horas):
        total_actual = self.asignacion_repository.obtener_horas_docente(docente.id)
        if not docente.puede_asignarse(total_actual + nuevas_horas):
            raise Exception("El docente supera el máximo permitido de horas.")
