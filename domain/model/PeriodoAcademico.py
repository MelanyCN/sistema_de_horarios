class PeriodoAcademico:
    def __init__(self, id, nombre, estado="abierto"):
        self.id = id
        self.nombre = nombre
        self.estado = estado

    def cerrar_periodo(self):
        self.estado = "cerrado"

    def esta_abierto(self):
        return self.estado == "abierto"
