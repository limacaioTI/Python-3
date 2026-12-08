import requests
import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("TOKEN_API_TMDB")

resposta_popular = requests.get(
    "https://api.themoviedb.org/3/movie/popular",
    headers={"Authorization": f"Bearer {TOKEN}"},
    params={"language": "pt-BR"},
)
resposta_popular.raise_for_status()
#print(resposta_popular.json())

#for filme in resposta_popular.json()["results"]:
#    print(filme["title"], filme["vote_average"])

resposta_people = requests.get(
    "https://api.themoviedb.org/3/movie/1368337/credits",
    headers={"Authorization": f"Bearer {TOKEN}"},
    params={"language": "pt-BR"}
)
resposta_people.raise_for_status()
#print(resposta_people.json())
for person in resposta_people.json()["cast"]:
    print(f"{person["name"]} -> {person["character"]}")
