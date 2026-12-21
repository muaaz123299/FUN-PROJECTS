import requests
while True:
    ask=input("enter a pokemon name:")
    url=f"https://pokeapi.co/api/v2/pokemon/{ask}"
    response=requests.get(url)
    r=response.status_code
    print("====== POKEMON FINDER ======")
    if r==200:
        data=response.json()
        print("NAME:",data["name"])
        print("HEIGHT:",data["height"])
        print("WEIGHT:",data["weight"])
        print("BASE EXPERENCE:",data["base_experience"])
        print("POKEMON ABILITIES:",data["abilities"][0]["ability"]["name"])
    else:
        print("POKEMON NOT FOUND")
