import requests

class PokeAPIError(Exception):
    """Custom exception for PokeAPI client errors."""
    pass

class PokeAPIClient:
    BASE_URL =  "https://pokeapi.co/api/v2"

    def _get(self,url):
        """
        Private wrapper method for making GET requests.
        Handles common network and HTTP exceptions by raising custom PokeAPIErrors.
        """
        try:
            response = requests.get(url, timeout=5)
            response.raise_for_status() # Raise an HTTPError if the response status code is 4xx or 5xx
            return response.json()
        except requests.exceptions.ConnectionError:
            raise PokeAPIError("No se pudo conectar a la API. Verifica tu conexión.")
        except requests.exceptions.Timeout:
            raise PokeAPIError("La API tardó demasiado en responder.")
        except requests.exceptions.HTTPError:
            raise PokeAPIError(f"Recurso no encontrado: {url}")
        except requests.exceptions.RequestException as e:
            raise PokeAPIError(f"Error inesperado: {e}")
    
    def get_pokemon_list(self, limit = 151):
        """Fetches a general list of Pokemon, limited to the specified amount."""
        return self._get(f"{self.BASE_URL}/pokemon?limit={limit}")
    
    def get_pokemon(self,name):
        """Fetches general data for a specific Pokemon by name."""
        return self._get(f"{self.BASE_URL}/pokemon/{name}")

    def get_species(self,name):
        """Fetches species data, which includes evolution chain references."""
        return self._get(f"{self.BASE_URL}/pokemon-species/{name}")
    
    def get_evolution_chain(self, url):
        """Fetches the full evolution chain data using a direct URL."""
        return self._get(url)
    
    def get_type_info(self,type_name):
        """Fetches detailed information for a specific type (used for damage relations)."""
        return self._get(f"{self.BASE_URL}/type/{type_name}")