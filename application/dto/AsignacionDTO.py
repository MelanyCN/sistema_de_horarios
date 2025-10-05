class AsignacionDTO:
    def __init__(self, id, docente_nombre, curso_nombre, horas_totales, periodo):
        self.id = id
        self.docente_nombre = docente_nombre
        self.curso_nombre = curso_nombre
        self.horas_totales = horas_totales
        self.periodo = periodo

    @staticmethod
    def from_entity(asignacion):
        return AsignacionDTO(
            asignacion.id,
            asignacion.docente.nombre,
            asignacion.curso.nombre,
            asignacion.horas_totales,
            asignacion.periodo.nombre if hasattr(asignacion.periodo, "nombre") else asignacion.periodo
        )

    def to_dict(self):
        return self.__dict__
