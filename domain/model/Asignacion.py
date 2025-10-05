class Asignacion:
    def __init__(self, id, docente, curso, periodo):
        self.id = id
        self.docente = docente
        self.curso = curso
        self.periodo = periodo
        self.horas_totales = curso.total_horas()

    def validar(self):
        if not self.docente.puede_asignarse(self.horas_totales):
            raise Exception(f"El docente {self.docente.nombre} excede las horas permitidas.")
