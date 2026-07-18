import pandas as pd
import requests
import numpy as np
import os

records = []

cache = "cache.csv"
def filterer(data):
    for record in data[1]:
        records.append({
            "country": record["country"]["value"],
            "gdp": record["value"]
        })
    

def get_data():
    records.clear()
    url=f"https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD/?format=json&date=2024:2024&page=1"
    
    response = requests.get(url)
    response.raise_for_status()
    data = response.json()
    pages = data[0]["pages"]
    page = 2
    filterer(data)
    
    while page <= pages:
        url=f"https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD/?format=json&date=2024:2024&page={page}"
    
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        
        filterer(data)
        page += 1
    records_df = pd.DataFrame(records)
    print("Successful Retrieval of Records using API!")
    return records_df
    
def cache_it(records):
    cache_df = pd.DataFrame()
    
    final_df = pd.concat([cache_df, records])
    final_df = final_df.drop_duplicates(subset= ["country"],keep="last")
    
    final_df.to_csv(cache, index=False)
    return print("Successful Caching!")
        
    
if __name__ == "__main__":
    df = pd.read_csv(cache, index_col=0)
    print(df.head())
