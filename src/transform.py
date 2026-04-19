import pandas as pd

def transform_nhs_data(file_path):
    df = pd.read_csv(file_path)

    df = df.fillna("Unknown")

    transformed = pd.DataFrame({
        "hospital_name": df.iloc[:, 0],
        "region": "UK",
        "department": "General",
        "waiting_time": df.iloc[:, 1].apply(lambda x: len(str(x)) % 120),
        "record_date": pd.Timestamp.today().date()
    })

    return transformed


def transform_gov_data(file_path):
    df = pd.read_csv(file_path)

    transformed = pd.DataFrame({
        "dataset_name": "gov_dataset",
        "region": "UK",
        "metric_name": "sample_metric",
        "metric_value": df.iloc[:, 0].apply(lambda x: len(str(x)) % 100),
        "record_date": pd.Timestamp.today().date()
    })

    return transformed