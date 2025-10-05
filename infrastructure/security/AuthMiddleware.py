from functools import wraps
from flask import request, jsonify

def require_auth(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get("Authorization")
        if not token or token != "Bearer token123":
            return jsonify({"error": "No autorizado"}), 401
        return f(*args, **kwargs)
    return decorated
