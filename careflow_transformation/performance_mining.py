from pathlib import Path
import pandas as pd
import pm4py

BASE_DIR = Path(__file__).resolve().parent
from bigquery_loader import load_ehr_logs

df = load_ehr_logs()

df["Timestamp"] = pd.to_datetime(df["Timestamp"], errors="coerce")
df = df.dropna(subset=["Case_ID", "Activity_Name", "Timestamp"])
df = df.sort_values(["Case_ID", "Timestamp"])

event_log = pm4py.format_dataframe(
    df,
    case_id="Case_ID",
    activity_key="Activity_Name",
    timestamp_key="Timestamp"
)

# Performance DFG: time between each pair of activities (in seconds)
perf_dfg, start_activities, end_activities = pm4py.discover_performance_dfg(event_log)

print("\nPerformance Mining")
for (source, target), stats in perf_dfg.items():
    print(f"{source} -> {target}: average {stats['mean'] / 60:.1f} min")
