import os
import sys
from flask import Flask, jsonify, request

# Garante que o diretório atual está no path para evitar ModuleNotFoundError no Render
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.insert(0, current_dir)

from services.swapi_service import SWAPIService
from utils.auth import require_api_key

app = Flask(__name__)

@app.route('/')
def health_check():
    return jsonify({
        "status": "online", 
        "message": "Star Wars Explorer API is running",
        "platform": "Render"
    }), 200

@app.route('/api/explore')
@require_api_key
def star_wars_explorer():
    """
    Endpoint principal para explorar o universo Star Wars.
    """
    resource = request.args.get("resource", "people")
    resource_id = request.args.get("id")
    search = request.args.get("search")
    sort_by = request.args.get("sort_by")
    order = request.args.get("order", "asc")
    resolve = request.args.get("resolve")

    try:
        if resource_id:
            data = SWAPIService.get_by_id(resource, resource_id)
            if resolve:
                data = SWAPIService.resolve_correlations(data, resolve.split(","))
            return jsonify(data)
        
        params = {}
        if search:
            params["search"] = search
        
        data = SWAPIService.get_resource(resource, params)
        results = data.get("results", [])

        if sort_by:
            results = SWAPIService.sort_results(results, sort_by, order)
            data["results"] = results

        return jsonify(data)

    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
