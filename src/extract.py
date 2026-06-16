import requests
import pandas as pd
from datetime import datetime
import os
# Change 'config' to all-caps 'CONFIG' here
from src.config_loader import CONFIG, BASE_DIR  

RAW_PATH = "data/raw/"

def fetch_nhs_like_data():
    # Use CONFIG in all-caps here
    url = CONFIG["apis"]["nhs_endpoint"]

    response = requests.get(url, timeout=15)
    response.raise_for_status()
    data = response.json()

    # Extract the nested organization list from the real NHS API response
    orgs = data.get("Organisations", [])
    df = pd.DataFrame(orgs)

    os.makedirs(RAW_PATH, exist_ok=True)

    file_path = f"{RAW_PATH}nhs_{datetime.now().date()}.csv"
    df.to_csv(file_path, index=False)

    return file_path


def fetch_gov_like_data():
    # Use CONFIG in all-caps here
    url = CONFIG["apis"]["gov_endpoint"]

    response = requests.get(url, timeout=15)
    response.raise_for_status()
    data = response.json()

    df = pd.DataFrame(data)

    os.makedirs(RAW_PATH, exist_ok=True)

    file_path = f"{RAW_PATH}gov_{datetime.now().date()}.csv"
    df.to_csv(file_path, index=False)

    return file_path