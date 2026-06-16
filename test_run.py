import sys
import os

# Dynamically append the current directory to Python path
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from src.extract import fetch_nhs_like_data, fetch_gov_like_data
from src.transform import transform_nhs_data, transform_gov_data
from src.load import load_hospital_data, load_gov_data

def run_local_sanity_check():
    print("🚀 Starting local pipeline sanity check...")
    
    # 1. Test NHS Pipeline
    print("\n[1/2] Testing NHS Pipeline...")
    print("-> Extracting...")
    raw_nhs = fetch_nhs_like_data()
    print(f"   Saved raw file to: {raw_nhs}")
    
    print("-> Transforming...")
    processed_nhs = transform_nhs_data(raw_nhs)
    print(f"   Saved processed file to: {processed_nhs}")
    
    print("-> Loading to DB...")
    load_hospital_data(processed_nhs)
    print("   NHS Data loaded successfully!")
    
    # 2. Test GOV Pipeline
    print("\n[2/2] Testing GOV Pipeline...")
    print("-> Extracting...")
    raw_gov = fetch_gov_like_data()
    print(f"   Saved raw file to: {raw_gov}")
    
    print("-> Transforming...")
    processed_gov = transform_gov_data(raw_gov)
    print(f"   Saved processed file to: {processed_gov}")
    
    print("-> Loading to DB...")
    load_gov_data(processed_gov)
    print("   GOV Data loaded successfully!")
    
    print("\n🎉 Success! The local ETL code is fully functional.")

if __name__ == "__main__":
    run_local_sanity_check()