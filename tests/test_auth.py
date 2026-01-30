import unittest
from flask import Flask, jsonify
from star_wars_api.utils.auth import require_api_key

class TestAuth(unittest.TestCase):
    def setUp(self):
        self.app = Flask(__name__)
        
        @self.app.route('/test')
        @require_api_key
        def test_route():
            return jsonify({"message": "success"})
        
        self.client = self.app.test_client()

    def test_auth_missing_key(self):
        response = self.client.get('/test')
        self.assertEqual(response.status_code, 401)
        self.assertIn("Não autorizado", response.get_json()["error"])

    def test_auth_invalid_key(self):
        response = self.client.get('/test', headers={"x-api-key": "wrong-key"})
        self.assertEqual(response.status_code, 401)

    def test_auth_valid_key(self):
        response = self.client.get('/test', headers={"x-api-key": "powerofdata-secret-key-2026"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["message"], "success")

if __name__ == '__main__':
    unittest.main()
