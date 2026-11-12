import os
from google.cloud import bigquery


def upload_data_to_bigquery():
    # Google Cloud configuration
    PROJECT_ID = "careflow-project-511015"
    DATASET_ID = "careflow_dataset"
    TABLE_ID = "raw_ehr_events"
    FILE_PATH = "raw_ehr_events.csv"

    # Initialize BigQuery client
    client = bigquery.Client(project=PROJECT_ID)

    # --------------------------------------------------
    # 1. Ensure Dataset Exists
    # --------------------------------------------------
    dataset_ref = bigquery.DatasetReference(
        PROJECT_ID,
        DATASET_ID
    )

    try:
        client.get_dataset(dataset_ref)
        print(f"Dataset '{DATASET_ID}' already exists.")

    except Exception:
        dataset = bigquery.Dataset(dataset_ref)
        dataset.location = "US"

        client.create_dataset(dataset)

        print(
            f"Created dataset "
            f"{PROJECT_ID}.{DATASET_ID}"
        )

    # --------------------------------------------------
    # 2. Configure BigQuery Load Job
    # --------------------------------------------------
    table_ref = dataset_ref.table(TABLE_ID)

    job_config = bigquery.LoadJobConfig(
        source_format=bigquery.SourceFormat.CSV,
        skip_leading_rows=1,
        autodetect=True,
        write_disposition=bigquery.WriteDisposition.WRITE_TRUNCATE,
    )

    # --------------------------------------------------
    # 3. Check CSV File Exists
    # --------------------------------------------------
    if not os.path.exists(FILE_PATH):
        raise FileNotFoundError(
            f"Could not find '{FILE_PATH}'. "
            "Make sure the CSV file is in the same "
            "folder as this Python script."
        )

    print()
    print(f"Uploading '{FILE_PATH}'...")
    print(
        f"Destination: "
        f"{PROJECT_ID}.{DATASET_ID}.{TABLE_ID}"
    )

    # --------------------------------------------------
    # 4. Upload CSV to BigQuery
    # --------------------------------------------------
    with open(FILE_PATH, "rb") as source_file:

        job = client.load_table_from_file(
            source_file,
            table_ref,
            job_config=job_config,
        )

    print("Waiting for BigQuery load job to finish...")

    # Wait for upload to complete
    job.result()

    # --------------------------------------------------
    # 5. Verify Upload
    # --------------------------------------------------
    table = client.get_table(table_ref)

    print()
    print("========================================")
    print("        UPLOAD SUCCESSFUL")
    print("========================================")
    print(f"Project : {PROJECT_ID}")
    print(f"Dataset : {DATASET_ID}")
    print(f"Table   : {TABLE_ID}")
    print(f"Rows    : {table.num_rows}")
    print("========================================")


if __name__ == "__main__":
    upload_data_to_bigquery()
