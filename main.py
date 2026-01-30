from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.interactors import (
    ListPokemonResponse,
    ListPokemonInteractor
)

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

    return {
        "items": [
            {
              "name": "bulbasaur",
              "url": "https://pokeapi.co/api/v2/pokemon/1/",
            },
            {
              "name": "ivysaur",
              "url": "https://pokeapi.co/api/v2/pokemon/2/",
            }
        ]
    }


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

