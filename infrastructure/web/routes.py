from flask import Blueprint
from infrastructure.web.controllers.DocenteController import DocenteController
from application.usecases.RegistrarDocente import RegistrarDocente
from infrastructure.persistence.repositories.DocenteRepositoryImpl import DocenteRepositoryImpl

routes = Blueprint("routes", __name__)

# Dependencias
docente_repository = DocenteRepositoryImpl()
registrar_docente_uc = RegistrarDocente(docente_repository)
docente_controller = DocenteController(registrar_docente_uc)

# Rutas
routes.route("/docentes", methods=["POST"])(docente_controller.registrar_docente)
