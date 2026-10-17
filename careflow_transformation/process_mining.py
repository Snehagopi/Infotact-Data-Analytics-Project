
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


# Inductive Miner: Discover a structured process model
print("\nInductive Miner Analysis")

inductive_net, initial_marking, final_marking = (
    pm4py.discover_petri_net_inductive(event_log)
)

inductive_path = BASE_DIR / "inductive_process_model.png"

pm4py.save_vis_petri_net(
    inductive_net,
    initial_marking,
    final_marking,
    str(inductive_path)
)

print("Inductive Miner model saved to:", inductive_path)

# Heuristics Miner: Discover frequent activity relationships
print("\nHeuristics Miner Analysis")

heuristics_net = pm4py.discover_heuristics_net(event_log)

heuristics_path = BASE_DIR / "heuristics_process_model.png"

pm4py.save_vis_heuristics_net(
    heuristics_net,
    str(heuristics_path)
)

print("Heuristics Miner model saved to:", heuristics_path)
