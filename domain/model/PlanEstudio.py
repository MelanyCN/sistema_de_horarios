class PlanEstudio:
    def __init__(self, id, anio, cursos=None, estado="vigente"):
        self.id = id
        self.anio = anio
        self.cursos = cursos or []
        self.estado = estado

    def agregar_curso(self, curso):
        self.cursos.append(curso)

    def obtener_cursos_vigentes(self):
        return [curso for curso in self.cursos if curso is not None]
