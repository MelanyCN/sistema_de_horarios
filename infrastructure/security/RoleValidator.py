def validar_rol(usuario, accion):
    if not usuario.tiene_permiso(accion):
        raise Exception("Acceso denegado para esta acción.")
