class Curso:
    def __init__(self, id, nombre, horas_teoria, horas_practica, turno, compartido=False):
        self.id = id
        self.nombre = nombre
        self.horas_teoria = horas_teoria
        self.horas_practica = horas_practica
        self.turno = turno
        self.compartido = compartido

    def total_horas(self):
        return self.horas_teoria + self.horas_practica
