from pathlib import Path
from google.cloud import bigquery
from google.oauth2 import service_account

PROJECT_ID = "careflow-project-511015"
DATASET_ID = f"{PROJECT_ID}.careflow_dataset"
TABLE_ID = f"{DATASET_ID}.stg_ehr_logs"

# Same service-account key that dbt uses
KEY_PATH = Path.home() / ".dbt" / "careflow-key.json"


def get_client():
    credentials = service_account.Credentials.from_service_account_file(KEY_PATH)
    return bigquery.Client(project=PROJECT_ID, credentials=credentials)


def load_ehr_logs():
    """Load the dbt staging table from BigQuery as a pandas DataFrame."""
    client = get_client()

    query = f"""
        SELECT Case_ID, Activity_Name, Timestamp
        FROM `{TABLE_ID}`
        ORDER BY Case_ID, Timestamp
    """
    df = client.query(query).to_dataframe()
    print("Rows loaded from BigQuery:", len(df))
    return df


def upload_dataframe(df, table_name):
    """Upload a DataFrame to BigQuery, replacing the table if it exists."""
    client = get_client()
    table_id = f"{DATASET_ID}.{table_name}"

    job_config = bigquery.LoadJobConfig(write_disposition="WRITE_TRUNCATE")
    job = client.load_table_from_dataframe(df, table_id, job_config=job_config)
    job.result()
    print(f"Uploaded {len(df)} rows to {table_id}")
