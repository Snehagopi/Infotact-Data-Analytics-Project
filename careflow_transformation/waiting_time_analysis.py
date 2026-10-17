from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
csv_path = BASE_DIR / "data" / "clean_ehr_logs.csv"

df = pd.read_csv(csv_path)
df["Timestamp"] = pd.to_datetime(df["Timestamp"], errors="coerce")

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

