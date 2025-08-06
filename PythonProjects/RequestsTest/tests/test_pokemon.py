import requests
import pytest

URL = 'https://api.pokemonbattle.ru/v2'
TOKEN = 'мой токен'
HEADER = {'Content-Type' : 'application/json', 'trainer_token' : TOKEN}
ID = 38027
def test_status_code_trainers():
    trainers = requests.get(url = f'{URL}/trainers')
    assert trainers.status_code == 200

def test_part_of_response_trainers():
    part_of_response = requests.get(url = f'{URL}/trainers/{ID}')
    assert part_of_response.json()["trainer_name"] == "SvetlanaKut"