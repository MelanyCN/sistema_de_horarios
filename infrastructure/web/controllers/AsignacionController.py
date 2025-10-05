from flask import request, jsonify

class AsignacionController:
    def __init__(self, asignar_curso_usecase):
        self.asignar_curso_usecase = asignar_curso_usecase

    def asignar_curso(self):
        data = request.json
        docente = data["docente"]
        curso = data["curso"]
        periodo = data["periodo"]
        asignacion_dto = self.asignar_curso_usecase.ejecutar(docente, curso, periodo)
        return jsonify({"message": "Asignación registrada", "asignacion": asignacion_dto.to_dict()})
