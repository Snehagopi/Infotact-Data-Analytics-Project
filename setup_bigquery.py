import os
from google.cloud import bigquery

def upload_data_to_bigquery():
    # Configuration for the updated 10,000-patient CareFlow dataset
    PROJECT_ID = os.getenv("GCP_PROJECT_ID", "your-gcp-project-id")
    DATASET_ID = "careflow_dataset"
    TABLE_ID = "raw_ehr_events"
    FILE_PATH = "raw_ehr_events.csv"  # Updated file containing 57,992 rows

    # Initialize the BigQuery client
    client = bigquery.Client(project=PROJECT_ID)

    # 1. Ensure Dataset Exists
    dataset_ref = client.dataset(DATASET_ID)
    try:
        client.get_dataset(dataset_ref)
        print(f"Dataset {DATASET_ID} already exists.")
    except Exception:
        dataset = bigquery.Dataset(dataset_ref)
        dataset.location = "US"
        dataset = client.create_dataset(dataset)
        print(f"Created dataset {dataset.project}.{dataset.dataset_id}")

    # 2. Configure the Load Job
    table_ref = dataset_ref.table(TABLE_ID)
    job_config = bigquery.LoadJobConfig(
        source_format=bigquery.SourceFormat.CSV,
        skip_leading_rows=1,      # Skip CSV header row
        autodetect=True,          # Automatically infer column types (Case_ID, Activity_Name, Timestamp)
        write_disposition=bigquery.WriteDisposition.WRITE_TRUNCATE, # Overwrite table on re-runs
    )

    # 3. Upload Data File to BigQuery
    if not os.path.exists(FILE_PATH):
        raise FileNotFoundError(f"Could not find {FILE_PATH}. Ensure Member 1's updated file is in the folder.")

    print(f"Uploading {FILE_PATH} (57,992 rows) to {DATASET_ID}.{TABLE_ID}...")[cite: 2]
    with open(FILE_PATH, "rb") as source_file:
        job = client.load_table_from_file(
            source_file, table_ref, job_config=job_config
        )

    # Wait for the large upload job to finish
    job.result()

    # 4. Verify the Upload
    table = client.get_table(table_ref)
    print(f"Success! Loaded {table.num_rows} rows into {PROJECT_ID}:{DATASET_ID}.{TABLE_ID}.")

if __name__ == "__main__":
    upload_data_to_bigquery()
