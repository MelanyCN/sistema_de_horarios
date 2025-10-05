class ReporteService:
    def __init__(self, asignacion_repository):
        self.asignacion_repository = asignacion_repository

    def generar_reporte_carga(self):
        asignaciones = self.asignacion_repository.obtener_todas()
        return asignaciones
