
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

# Process Variants Analysis
variants = pm4py.get_variants(event_log)

print("\nProcess Variants Analysis")
print("Total unique process variants:", len(variants))

# Show the 10 most common process variants
variant_counts = sorted(
    [(variant, count) for variant, count in variants.items()],
    key=lambda item: item[1],
    reverse=True
)

for i, (variant, count) in enumerate(variant_counts[:10], start=1):
    print(f"\nVariant {i}:")
    print("Activity sequence:", variant)
    print("Number of cases:", count)


# Activity Transition Waiting-Time Analysis
print("\nActivity Transition Waiting-Time Analysis")

df_analysis = df.sort_values(["Case_ID", "Timestamp"]).copy()

df_analysis["Next_Activity"] = (
    df_analysis.groupby("Case_ID")["Activity_Name"].shift(-1)
)
df_analysis["Next_Timestamp"] = (
    df_analysis.groupby("Case_ID")["Timestamp"].shift(-1)
)

df_analysis["Wait_Minutes"] = (
    df_analysis["Next_Timestamp"] - df_analysis["Timestamp"]
).dt.total_seconds() / 60

transitions = df_analysis.dropna(
    subset=["Next_Activity", "Wait_Minutes"]
).copy()

transition_summary = (
    transitions.groupby(["Activity_Name", "Next_Activity"])
    .agg(
        transition_count=("Wait_Minutes", "size"),
        average_wait_minutes=("Wait_Minutes", "mean"),
        median_wait_minutes=("Wait_Minutes", "median")
    )
    .reset_index()
    .sort_values("average_wait_minutes", ascending=False)
)

print(transition_summary.to_string(index=False))

transition_summary.to_csv(
    BASE_DIR / "transition_waiting_times.csv",
    index=False
)

print("\nWaiting-time report saved as transition_waiting_times.csv")
