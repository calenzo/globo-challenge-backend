from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.interactors.list_pokemon_interactor import ListPokemonInteractor

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

URL_API_POK = 'https://pokeapi.co/api/v2/'


@app.get("/pokemon")
def list_pokemon():
    interactor = ListPokemonInteractor(
        url_api_pok=URL_API_POK
    )

    result = interactor.run()

    return result()


@app.post("/pokemon")
def list_pokemon(id):
    print('id', id)
    return {}


@app.put("/pokemon/{id}")
def list_pokemon(id):
    print('id', id)
    return {}


@app.delete("/pokemon/{id}")
def list_pokemon(id):
    print('id', id)
    return {}

