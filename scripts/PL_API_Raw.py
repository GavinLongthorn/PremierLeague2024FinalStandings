import os
import requests
import pandas as pd
from dotenv import load_dotenv

load_dotenv(override=True)

headers = {
    'x-apisports-key': os.getenv('RAPIDAPI_KEY'),
}

params = {
    'league': os.getenv('LEAGUE_ID'),
    'season': os.getenv('SEASON')
}

url = os.getenv('RAPIDAPI_URL')


response = requests.get(url, headers=headers, params=params)

data = response.json()
standings_list = data['response'][0]['league']['standings'][0]

df = pd.json_normalize(standings_list)

df.columns = df.columns.str.replace('.', '_', regex=False)

from sqlalchemy import create_engine

db_connection_str = 'postgresql://airflow:airflow@localhost:5432/airflow'
db_connection = create_engine(db_connection_str)

df.to_sql('stg_pl_standings', db_connection, if_exists='replace', index=False)
print("Data successfully loaded into the database!")

print(df.head())
