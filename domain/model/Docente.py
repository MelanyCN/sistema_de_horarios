class Docente:
    def __init__(self, id, nombre, dni, categoria, tipo_contrato, estado, fecha_contratacion):
        self.id = id
        self.nombre = nombre
        self.dni = dni
        self.categoria = categoria
        self.tipo_contrato = tipo_contrato
        self.estado = estado
        self.fecha_contratacion = fecha_contratacion

    def puede_asignarse(self, horas):
        """Verifica si el docente puede asumir más horas según su categoría."""
        max_horas = self._max_horas_por_categoria()
        return horas <= max_horas

    def _max_horas_por_categoria(self):
        """Define los límites de carga horaria según la categoría del docente."""
        limites = {"principal": 20, "asociado": 16, "auxiliar": 12}
        return limites.get(self.categoria.lower(), 12)
