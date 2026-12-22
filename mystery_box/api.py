import requests
def get_fact():
    url="https://uselessfacts.jsph.pl/api/v2/facts/random?language=en"
    response=requests.get(url)
    response.status_code
    data=response.json()
    response.raise_for_status()
    print("INTERESTING FACT:",data["text"])