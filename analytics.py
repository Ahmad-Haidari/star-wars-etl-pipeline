import os
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine

# --------------------

# Load environment variables

# --------------------

load_dotenv()

DB_USER = os.getenv("POSTGRES_USER")
DB_PASS = os.getenv("POSTGRES_PASSWORD")
DB_HOST = os.getenv("POSTGRES_HOST")
DB_PORT = os.getenv("POSTGRES_PORT")
DB_NAME = os.getenv("POSTGRES_DB")

engine = create_engine(f"postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}")

# --------------------

# Load characters table

# --------------------

df = pd.read_sql("SELECT * FROM characters", engine)

print("✅ Total characters:", len(df))
print("\n--- Sample Characters ---")
print(df.head())

# --------------------

# 1 Tallest 10 characters

# --------------------

tallest = df.sort_values(by="height", ascending=False).head(10)
print("\n--- Tallest 10 Characters ---")
print(tallest[["name", "height", "homeworld_name"]])

# --------------------

# 2 Average height per climate

# --------------------

avg_height = df.groupby("homeworld_climate")["height"].mean().reset_index()
print("\n--- Average Height by Homeworld Climate ---")
print(avg_height)

# --------------------

# 3 Number of characters per planet

# --------------------

count_per_planet = df.groupby("homeworld_name")["name"].count().reset_index().rename(columns={"name": "character_count"})
print("\n--- Number of Characters per Planet ---")
print(count_per_planet.sort_values(by="character_count", ascending=False))
