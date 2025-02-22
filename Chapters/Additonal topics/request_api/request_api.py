import requests

base_url = "https://pokeapi.co/api/v2/"

def pokemon_info(name):
    url = f"{base_url}/pokemon/{name}"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json() # Give data for pokemon in dictionary
        return data

    else:
        print(f"Error: Unable to fetch data for {name}")
        return 0

pokemon_name = "pikachu"
pokemon_data = pokemon_info(pokemon_name)

print(f"Name : {pokemon_data["name"]}") 
print(f"ID : {pokemon_data["id"]}")
print(f"Height : {pokemon_data["height"]}")
print(f"Weight : {pokemon_data["weight"]}")