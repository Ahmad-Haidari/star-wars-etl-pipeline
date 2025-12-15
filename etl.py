import os
import requests
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine
load_dotenv()

# --------------------
# Database connection
# --------------------
engine = create_engine(
    f"postgresql://{os.getenv('POSTGRES_USER')}:"
    f"{os.getenv('POSTGRES_PASSWORD')}@"
    f"{os.getenv('POSTGRES_HOST')}:"
    f"{os.getenv('POSTGRES_PORT')}/"
    f"{os.getenv('POSTGRES_DB')}"
)

BASE_URL = "https://swapi.dev/api"

# --------------------
# Fetch paginated people
# --------------------
def fetch_people():
    people = []
    url = f"{BASE_URL}/people/"

    while url:
        res = requests.get(url).json()
        people.extend(res["results"])
        url = res["next"]

    return people

# --------------------
# Fetch & cache planets
# --------------------
planet_cache = {}

def get_planet(url):
    if url not in planet_cache:
        planet_cache[url] = requests.get(url).json()
    return planet_cache[url]

# --------------------
# ETL
# --------------------
people = fetch_people()
rows = []

for p in people:
    planet = get_planet(p["homeworld"])

    rows.append({
        "name": p["name"],
        "height": pd.to_numeric(p["height"], errors="coerce"),
        "mass": pd.to_numeric(p["mass"], errors="coerce"),
        "homeworld_name": planet["name"],
        "homeworld_climate": planet["climate"]
    })

df = pd.DataFrame(rows)

# --------------------
# Load to Postgres
# --------------------
df.to_sql(
    "characters",
    engine,
    if_exists="replace",
    index=False
)

print(" ETL completed successfully")
