import requests
import pandas as pd
from datetime import datetime
import os

RAW_PATH = "data/raw/"

def fetch_nhs_like_data():
    # Simulated NHS API (replace with real NHS endpoints later)
    url = "https://api.sampleapis.com/health/hospitals"

    response = requests.get(url)
    data = response.json()

    df = pd.DataFrame(data)

    os.makedirs(RAW_PATH, exist_ok=True)

    file_path = f"{RAW_PATH}nhs_{datetime.now().date()}.csv"
    df.to_csv(file_path, index=False)

    return file_path


def fetch_gov_like_data():
    # Simulated UK gov dataset API
    url = "https://api.sampleapis.com/futurama/characters"

    response = requests.get(url)
    data = response.json()

    df = pd.DataFrame(data)

    file_path = f"{RAW_PATH}gov_{datetime.now().date()}.csv"
    df.to_csv(file_path, index=False)

    return file_path