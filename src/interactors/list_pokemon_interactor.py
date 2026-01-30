import requests


class ListPokemonResponse:
    def __init__(self, pokemons):
        self.pokemons = pokemons

    def __call__(self):
        return self.pokemons


class ListPokemonInteractor:
    def __init__(self, url_api_pok):
        self.url_api_pok = url_api_pok

    def _list_pokemons(self):
        return requests.get(f'{self.url_api_pok}/pokemon')

    def run(self):
        pokemons = self._list_pokemons()
        response = ListPokemonResponse(pokemons)
        return response



