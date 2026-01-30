import unittest
from unittest.mock import patch, MagicMock
from star_wars_api.services.swapi_service import SWAPIService

class TestSWAPIService(unittest.TestCase):

    @patch('requests.get')
    def test_get_resource_success(self, mock_get):
        # Configura o mock
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"results": [{"name": "Luke Skywalker"}]}
        mock_get.return_value = mock_response

        result = SWAPIService.get_resource("people")
        
        self.assertEqual(result["results"][0]["name"], "Luke Skywalker")
        mock_get.assert_called_once_with("https://swapi.dev/api/people/", params=None)

    def test_sort_results_asc(self):
        results = [
            {"name": "B", "height": "170"},
            {"name": "A", "height": "180"},
            {"name": "C", "height": "150"}
        ]
        sorted_results = SWAPIService.sort_results(results, "name", "asc")
        self.assertEqual(sorted_results[0]["name"], "A")
        self.assertEqual(sorted_results[2]["name"], "C")

    def test_sort_results_numeric(self):
        results = [
            {"name": "Luke", "height": "172"},
            {"name": "C-3PO", "height": "167"},
            {"name": "R2-D2", "height": "96"}
        ]
        # Ordenação numérica por altura
        sorted_results = SWAPIService.sort_results(results, "height", "asc")
        self.assertEqual(sorted_results[0]["name"], "R2-D2") # 96
        self.assertEqual(sorted_results[2]["name"], "Luke") # 172

if __name__ == '__main__':
    unittest.main()
