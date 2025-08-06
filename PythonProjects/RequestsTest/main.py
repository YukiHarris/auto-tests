import requests

URL = 'https://api.pokemonbattle.ru/v2'
TOKEN = 'мой токен'
HEADER = {'Content-Type' : 'application/json', 'trainer_token' : TOKEN}
body_createpokemon = {
    "name": "generate",
    "photo_id": -1
}

createpokemon = requests.post(url = f'{URL}/pokemons', headers = HEADER, json = body_createpokemon)
print(createpokemon.text)

response_data = createpokemon.json()
pokemon_id = response_data["id"]

body_changename = {
    "pokemon_id": pokemon_id,
    "name": "generate",
    "photo_id": -1
}

change_name = requests.put(url = f'{URL}/pokemons', headers = HEADER, json = body_changename)
print(change_name.text)

body_catchpokemon = {
    "pokemon_id": pokemon_id
}

catch_pokemon =  requests.post(url = f'{URL}/trainers/add_pokeball', headers = HEADER, json = body_catchpokemon)
print(catch_pokemon.text)