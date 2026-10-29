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
