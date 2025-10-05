from application.dto.AsignacionDTO import AsignacionDTO

class GenerarReporteCarga:
    def __init__(self, reporte_service):
        self.reporte_service = reporte_service

    def ejecutar(self):
        asignaciones = self.reporte_service.generar_reporte_carga()
        return [AsignacionDTO.from_entity(a).to_dict() for a in asignaciones]
