from domain.model.Asignacion import Asignacion

class AsignacionService:
    def crear_asignacion(self, docente, curso, periodo):
        asignacion = Asignacion(id=None, docente=docente, curso=curso, periodo=periodo)
        asignacion.validar()
        return asignacion
