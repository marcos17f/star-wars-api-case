import requests
from typing import List, Dict, Any, Optional

class SWAPIService:
    BASE_URL = "https://swapi.dev/api"

    @staticmethod
    def get_resource(resource: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Busca recursos na SWAPI com suporte a filtros (search) e paginação.
        """
        url = f"{SWAPIService.BASE_URL}/{resource}/"
        response = requests.get(url, params=params)
        response.raise_for_status()
        return response.json()

    @staticmethod
    def get_by_id(resource: str, resource_id: str) -> Dict[str, Any]:
        """
        Busca um recurso específico por ID.
        """
        url = f"{SWAPIService.BASE_URL}/{resource}/{resource_id}/"
        response = requests.get(url)
        response.raise_for_status()
        return response.json()

    @staticmethod
    def resolve_correlations(data: Dict[str, Any], fields_to_resolve: List[str]) -> Dict[str, Any]:
        """
        Resolve URLs correlacionadas para nomes ou dados básicos para melhorar a experiência do usuário.
        Exemplo: Transforma uma lista de URLs de personagens em uma lista de nomes.
        """
        resolved_data = data.copy()
        for field in fields_to_resolve:
            if field in resolved_data and isinstance(resolved_data[field], list):
                names = []
                # Limitamos a resolução para evitar excesso de chamadas em um case técnico
                for url in resolved_data[field][:5]: 
                    try:
                        res = requests.get(url)
                        if res.status_code == 200:
                            names.append(res.json().get("name") or res.json().get("title"))
                    except Exception:
                        continue
                resolved_data[f"{field}_names"] = names
        return resolved_data

    @staticmethod
    def sort_results(results: List[Dict[str, Any]], sort_by: str, order: str = "asc") -> List[Dict[str, Any]]:
        """
        Ordena os resultados com base em uma chave específica.
        """
        if not results or sort_by not in results[0]:
            return results
        
        reverse = (order.lower() == "desc")
        try:
            # Tenta converter para float se for numérico para ordenação correta
            return sorted(
                results, 
                key=lambda x: float(x[sort_by].replace(',', '')) if isinstance(x[sort_by], str) and x[sort_by].replace(',', '').replace('.', '').isdigit() else x[sort_by],
                reverse=reverse
            )
        except (ValueError, TypeError):
            return sorted(results, key=lambda x: str(x[sort_by]), reverse=reverse)
