import httpx
from random import randint

url = "https://pokeapi.co/api/v2"

def create_pokemon() -> dict:

    data = {}
    num_of_pokemon = randint(1, 1025)

    with httpx.Client(base_url=url, timeout=10.0) as client:
        try:
            response = client.get(f"/pokemon/{num_of_pokemon}")
            response.raise_for_status()
            pokemon_json = response.json()

            # картинка покемона
            if pokemon_json['sprites']['front_female'] != None:
                pokemon_image_url = pokemon_json['sprites']['front_female']
            else:
                pokemon_image_url = pokemon_json['sprites']['front_default']

            # cтаты покемона
            data.update({
                'id' : pokemon_json['id'],
                'name' : pokemon_json['name'],
                'hp' : pokemon_json['stats'][0]['base_stat'],
                'attack' : pokemon_json['stats'][1]['base_stat'],
                'defense' : pokemon_json['stats'][2]['base_stat'],
                'speed' : pokemon_json['stats'][5]['base_stat'],
                'image_url' : pokemon_image_url,
                'abilities' : pokemon_json['abilities']
            })


            
        except httpx.HTTPStatusError:
            print("Ошибка: такого покемона не существует")
        except httpx.RequestError:
            print("Ошибка: плохое подключеине сети")

    return data
