class DocenteDTO:
    def __init__(self, id, nombre, dni, categoria, tipo_contrato, estado, fecha_contratacion):
        self.id = id
        self.nombre = nombre
        self.dni = dni
        self.categoria = categoria
        self.tipo_contrato = tipo_contrato
        self.estado = estado
        self.fecha_contratacion = fecha_contratacion

    @staticmethod
    def from_entity(docente):
        return DocenteDTO(
            docente.id,
            docente.nombre,
            docente.dni,
            docente.categoria,
            docente.tipo_contrato,
            docente.estado,
            docente.fecha_contratacion
        )

    def to_dict(self):
        return self.__dict__
