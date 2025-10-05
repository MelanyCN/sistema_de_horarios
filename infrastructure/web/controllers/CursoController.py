from flask import request, jsonify

class CursoController:
    def __init__(self, curso_repository):
        self.curso_repository = curso_repository

    def listar_cursos(self):
        cursos = [c.__dict__ for c in self.curso_repository._data.values()]
        return jsonify(cursos)
