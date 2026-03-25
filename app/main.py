import requests
import pandas as pd
import psycopg2
from sqlalchemy import create_engine
import time

print ("Waiting for database...")
time.sleep(5)

# connection
engine = create_engine("postgresql://user:password@db:5432/pipeline_db")

print("Fetching data...")
url = "https://jsonplaceholder.typicode.com/posts"
data = requests.get(url).json()

df = pd.DataFrame(data)
df = df[["userId", "id", "title"]]

print("Saving in PostgreSQL...")
df.to_sql("posts", engine, if_exists="replace", index=False)

print("Pipline running correctle with PostgreSQL 🚀")