import os
from functools import wraps
from flask import request, jsonify

# Em um ambiente real, isso viria do Secret Manager ou variáveis de ambiente
VALID_API_KEYS = {"powerofdata-secret-key-2026"}

def require_api_key(f):
    """
    Decorator para validar a API Key nas requisições.
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        api_key = request.headers.get("x-api-key")
        if not api_key or api_key not in VALID_API_KEYS:
            return jsonify({"error": "Não autorizado. API Key inválida ou ausente."}), 401
        return f(*args, **kwargs)
    return decorated_function
