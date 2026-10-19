from pathlib import Path
from google.cloud import bigquery
from google.oauth2 import service_account

PROJECT_ID = "careflow-project-511015"
TABLE_ID = f"{PROJECT_ID}.careflow_dataset.stg_ehr_logs"

# Same service-account key that dbt uses
KEY_PATH = Path.home() / ".dbt" / "careflow-key.json"


def load_ehr_logs():
    """Load the dbt staging table from BigQuery as a pandas DataFrame."""
    credentials = service_account.Credentials.from_service_account_file(KEY_PATH)
    client = bigquery.Client(project=PROJECT_ID, credentials=credentials)

    query = f"""
        SELECT Case_ID, Activity_Name, Timestamp
        FROM `{TABLE_ID}`
        ORDER BY Case_ID, Timestamp
    """
    df = client.query(query).to_dataframe()
    print("Rows loaded from BigQuery:", len(df))
    return df
