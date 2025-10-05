class Usuario:
    def __init__(self, id, username, password, rol):
        self.id = id
        self.username = username
        self.password = password
        self.rol = rol  # superadmin, comité, director, secretario, etc

    def tiene_permiso(self, accion):
        permisos = {
            "superadmin": ["crear", "editar", "eliminar", "ver"],
            "comité": ["asignar", "ver"],
            "director": ["ver"]
        }
        return accion in permisos.get(self.rol, [])
