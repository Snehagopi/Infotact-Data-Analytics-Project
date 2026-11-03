from pathlib import Path
import pandas as pd
import pm4py
import json

BASE_DIR = Path(__file__).resolve().parent
from bigquery_loader import load_ehr_logs, upload_dataframe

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


# Transition metrics (count + time in minutes)
dfg, _, _ = pm4py.discover_dfg(event_log)

rows = []
for (source, target), stats in perf_dfg.items():
    rows.append({
        "source_activity": source,
        "target_activity": target,
        "transition_count": dfg[(source, target)],
        "mean_minutes": stats["mean"] / 60,
        "median_minutes": stats["median"] / 60,
        "min_minutes": stats["min"] / 60,
        "max_minutes": stats["max"] / 60,
    })

transition_metrics = pd.DataFrame(rows).sort_values("mean_minutes", ascending=False)
print(transition_metrics.to_string(index=False))

transition_metrics.to_csv(BASE_DIR / "performance_transition_metrics.csv", index=False)
print("Saved performance_transition_metrics.csv")


# Variant counts and case durations
case_summary = (
    event_log.groupby("case:concept:name")
    .agg(
        variant=("concept:name", " -> ".join),
        start_time=("time:timestamp", "min"),
        end_time=("time:timestamp", "max"),
    )
    .reset_index()
)
case_summary["duration_minutes"] = (
    case_summary["end_time"] - case_summary["start_time"]
).dt.total_seconds() / 60

variant_metrics = (
    case_summary.groupby("variant")
    .agg(
        case_count=("duration_minutes", "size"),
        mean_minutes=("duration_minutes", "mean"),
        median_minutes=("duration_minutes", "median"),
        max_minutes=("duration_minutes", "max"),
    )
    .reset_index()
    .sort_values("case_count", ascending=False)
)
variant_metrics["case_percent"] = (
    variant_metrics["case_count"] / variant_metrics["case_count"].sum() * 100
)
print(variant_metrics.to_string(index=False))

variant_metrics.to_csv(BASE_DIR / "performance_variant_metrics.csv", index=False)
print("Saved performance_variant_metrics.csv")

# Activity time: time from each activity until the next one in the same case
# (data has one timestamp per event, so this is service + waiting time combined)
activity_times = event_log[["case:concept:name", "concept:name", "time:timestamp"]].copy()
activity_times["next_timestamp"] = (
    activity_times.groupby("case:concept:name")["time:timestamp"].shift(-1)
)
activity_times["activity_minutes"] = (
    activity_times["next_timestamp"] - activity_times["time:timestamp"]
).dt.total_seconds() / 60

activity_metrics = (
    activity_times.dropna(subset=["activity_minutes"])
    .groupby("concept:name")["activity_minutes"]
    .agg(
        event_count="size",
        mean_minutes="mean",
        median_minutes="median",
        max_minutes="max",
    )
    .reset_index()
    .rename(columns={"concept:name": "activity"})
    .sort_values("mean_minutes", ascending=False)
)
print(activity_metrics.to_string(index=False))

activity_metrics.to_csv(BASE_DIR / "performance_activity_metrics.csv", index=False)
print("Saved performance_activity_metrics.csv")

# Process graph for Power BI custom visuals (nodes + edges)
activity_counts = event_log["concept:name"].value_counts()
nodes = pd.DataFrame({
    "activity": activity_counts.index,
    "event_count": activity_counts.values,
})
nodes["is_start"] = nodes["activity"].isin(start_activities.keys())
nodes["is_end"] = nodes["activity"].isin(end_activities.keys())
nodes.to_csv(BASE_DIR / "process_graph_nodes.csv", index=False)

edges = transition_metrics.rename(
    columns={"source_activity": "source", "target_activity": "target"}
)

graph = {
    "nodes": nodes.to_dict(orient="records"),
    "edges": edges.to_dict(orient="records"),
}
with open(BASE_DIR / "process_graph.json", "w") as f:
    json.dump(graph, f, indent=2)
print("Saved process_graph_nodes.csv and process_graph.json")

# Export mining outputs to BigQuery for Power BI
upload_dataframe(transition_metrics, "pm_transition_metrics")
upload_dataframe(variant_metrics, "pm_variant_metrics")
upload_dataframe(activity_metrics, "pm_activity_metrics")
upload_dataframe(nodes, "pm_process_graph_nodes")
