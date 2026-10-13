
from pathlib import Path
import pandas as pd
import pm4py

# Load the cleaned EHR event log
BASE_DIR = Path(__file__).resolve().parent
csv_path = BASE_DIR / "data" / "clean_ehr_logs.csv"

df = pd.read_csv(csv_path)

# Prepare data for PM4Py
df["Case_ID"] = df["Case_ID"].astype(str).str.strip()
df["Activity_Name"] = df["Activity_Name"].astype(str).str.strip()
df["Timestamp"] = pd.to_datetime(df["Timestamp"], errors="coerce")

df = df.dropna(subset=["Case_ID", "Activity_Name", "Timestamp"])
df = df.sort_values(["Case_ID", "Timestamp"])

# Convert dataframe into a process mining event log
event_log = pm4py.format_dataframe(
    df,
    case_id="Case_ID",
    activity_key="Activity_Name",
    timestamp_key="Timestamp"
)

# Discover the Directly-Follows Graph (DFG)
dfg, start_activities, end_activities = pm4py.discover_dfg(event_log)

print("Process Mining Results")
print("Cases:", event_log["case:concept:name"].nunique())
print("Events:", len(event_log))
print("Activities:", event_log["concept:name"].nunique())
print("Start activities:", start_activities)
print("End activities:", end_activities)
print("Activity transitions:", len(dfg))

# Display the discovered process map
pm4py.view_dfg(dfg, start_activities, end_activities)


pm4py.save_vis_dfg(
    dfg,
    start_activities,
    end_activities,
    "process_map.png"
)
print("Process map saved as process_map.png")
