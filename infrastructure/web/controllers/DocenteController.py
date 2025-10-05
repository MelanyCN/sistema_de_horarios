from flask import request, jsonify
from infrastructure.security.AuthMiddleware import require_auth

class DocenteController:
    def __init__(self, registrar_docente_usecase):
        self.registrar_docente_usecase = registrar_docente_usecase

    @require_auth
    def registrar_docente(self):
        data = request.json
        docente_dto = self.registrar_docente_usecase.ejecutar(data)
        return jsonify({"message": "Docente registrado", "docente": docente_dto.to_dict()})
