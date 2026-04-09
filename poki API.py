import requests

base_url = "https://pokeapi.co/api/v2"

def get_pokemon_info(name):
    url = f"{base_url}/pokemon/{name}"
    response = requests.get(url)

    if response.status_code == 200:
        pokemon_data = response.json()
        return pokemon_data
    else:
        print(f" failed to retrieve data {response.status_code}")

pokemon_name = "charmandar"
pokemon_info = get_pokemon_info(pokemon_name)

if pokemon_info:
    print(f"name {pokemon_info["name"]}")
    print(f"ID {pokemon_info["ID"]}")
    print(f"height {pokemon_info["name"]}")
    print(f"weight {pokemon_info["name"]}")
