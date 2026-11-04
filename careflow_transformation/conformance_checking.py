from pathlib import Path
import pandas as pd
import pm4py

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


# Reference (ideal) hospital pathway
REFERENCE_PATH = ["Registration", "Triage", "Doctor", "X-Ray", "Discharge"]

reference_df = pd.DataFrame({
    "case_id": "reference",
    "activity": REFERENCE_PATH,
    "timestamp": pd.date_range("2024-01-01", periods=len(REFERENCE_PATH), freq="min"),
})
reference_log = pm4py.format_dataframe(
    reference_df,
    case_id="case_id",
    activity_key="activity",
    timestamp_key="timestamp"
)

# Petri net of the reference model
net, initial_marking, final_marking = pm4py.discover_petri_net_inductive(reference_log)
pm4py.write_pnml(net, initial_marking, final_marking, str(BASE_DIR / "reference_model.pnml"))
pm4py.save_vis_petri_net(net, initial_marking, final_marking, str(BASE_DIR / "reference_model.png"))
print("Saved reference_model.pnml and reference_model.png")


# Alignment-based conformance checking (one result per patient case)
log = pm4py.convert_to_event_log(event_log)
alignments = pm4py.conformance_diagnostics_alignments(log, net, initial_marking, final_marking)

rows = []
for trace, result in zip(log, alignments):
    moves = result["alignment"]
    
    extra_events = [log_move for log_move, model_move in moves if model_move == ">>"]
    skipped_steps = [model_move for log_move, model_move in moves
                     if log_move == ">>" and model_move is not None]

    rows.append({
        "case_id": trace.attributes["concept:name"],
        "variant": " -> ".join(event["concept:name"] for event in trace),
        "fitness": result["fitness"],
        "is_conformant": result["fitness"] == 1.0,
        "extra_event_count": len(extra_events),
        "skipped_step_count": len(skipped_steps),
        "deviations": ", ".join(extra_events + [f"skipped {s}" for s in skipped_steps]),
    })

conformance_cases = pd.DataFrame(rows)
print(conformance_cases["is_conformant"].value_counts())

conformance_cases.to_csv(BASE_DIR / "conformance_case_results.csv", index=False)
print("Saved conformance_case_results.csv")

# Fitness and precision scores (alignments + token-based replay)
alignment_fitness = pm4py.fitness_alignments(event_log, net, initial_marking, final_marking)
alignment_precision = pm4py.precision_alignments(event_log, net, initial_marking, final_marking)

tbr_fitness = pm4py.fitness_token_based_replay(event_log, net, initial_marking, final_marking)
tbr_precision = pm4py.precision_token_based_replay(event_log, net, initial_marking, final_marking)

conformance_scores = pd.DataFrame([
    {
        "method": "alignments",
        "percent_conformant_cases": alignment_fitness["percentage_of_fitting_traces"],
        "average_case_fitness": alignment_fitness["average_trace_fitness"],
        "log_fitness": alignment_fitness["log_fitness"],
        "precision": alignment_precision,
    },
    {
        "method": "token_based_replay",
        "percent_conformant_cases": tbr_fitness["percentage_of_fitting_traces"],
        "average_case_fitness": tbr_fitness["average_trace_fitness"],
        "log_fitness": tbr_fitness["log_fitness"],
        "precision": tbr_precision,
    },
])
print(conformance_scores.to_string(index=False))

conformance_scores.to_csv(BASE_DIR / "conformance_scores.csv", index=False)
print("Saved conformance_scores.csv")


# Export conformance outputs to BigQuery for Power BI
upload_dataframe(conformance_cases, "pm_conformance_cases")
upload_dataframe(conformance_scores, "pm_conformance_scores")
