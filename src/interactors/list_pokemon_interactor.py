import requests


class ListPokemonResponse:
    def __init__(self, pokemons):
        self.pokemons = pokemons

    def __call__(self):
        return {"items": self.pokemons}


class ListPokemonInteractor:
    def __init__(self, url_api_pok):
        self.url_api_pok = url_api_pok

    def _list_pokemons(self):
        response = requests.get(f'{self.url_api_pok}/pokemon').json()
        return response.get('results')

    def run(self):
        pokemons = self._list_pokemons()
        response = ListPokemonResponse(pokemons)
        return response



