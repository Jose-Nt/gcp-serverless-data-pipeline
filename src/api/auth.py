from flask import request, jsonify
from functools import wraps
import os


def require_token(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        """
        Analyze the auth token and compare with API_TOKEN enviroment variable.
        """
        token = request.args.get("token")

        if not token:
            return jsonify({"error": "Token not provided"}), 401

        if token != os.getenv('API_TOKEN'):
            return jsonify({"error": "Invalid authentication token"}), 403

        return f(*args, **kwargs)
    
    return decorated