# CareFlow Process Mining

This is my process mining project on hospital EHR data. The goal was to see how
patients actually move through the hospital (Registration, Triage, Doctor, X-Ray,
Discharge), where they wait the most, and why some patients take longer.

## How it works

1. The raw EHR events are stored in BigQuery (`raw_ehr_events`).
2. I used dbt to clean this data. The model `stg_ehr_logs` splits the raw rows
   into Case_ID, Activity_Name and Timestamp.
3. `bigquery_loader.py` reads the `stg_ehr_logs` table into a pandas dataframe.
4. Then I used PM4Py for the process mining part.

## Files

- `models/staging/stg_ehr_logs.sql` - dbt staging model
- `analyses/` - SQL queries I used to check missing values and sort the events
- `bigquery_loader.py` - loads the cleaned data from BigQuery
- `process_mining.py` - process map, variants, inductive miner and heuristics miner
- `waiting_time_analysis.py` - waiting time between each pair of activities
- `careflow_process_mining.ipynb` - Colab notebook with the whole analysis and findings
- `performance_mining.py` - PM4Py performance DFG, activity times, variant metrics, process graph export
- `conformance_checking.py` - reference model, alignment conformance checking, fitness and precision


Output files:
- `process_map.png`, `inductive_process_model.png`, `heuristics_process_model.png`, `performance_dfg.png`
- `transition_waiting_times.csv`, `variant_case_durations.csv`
- `performance_transition_metrics.csv`, `performance_activity_metrics.csv`, `performance_variant_metrics.csv`
- `process_graph.json`, `process_graph_nodes.csv` - process graph for Power BI custom visuals
- `reference_model.pnml`, `reference_model.png` - reference (ideal) pathway as a Petri net
- `conformance_case_results.csv`, `conformance_scores.csv` - conformance result per case and overall scores


## How to run

Install the packages:
```
pip install dbt-bigquery pm4py pandas google-cloud-bigquery db-dtypes
```

You need the BigQuery service account key at `~/.dbt/careflow-key.json`.
Then:
```
dbt run --select stg_ehr_logs
python process_mining.py
python waiting_time_analysis.py
python performance_mining.py
python conformance_checking.py

```
Note: `conformance_checking.py` rewrites `reference_model.pnml` with new IDs on every run.
The model stays the same, so run `git restore reference_model.pnml` before committing.

## What I found

- The data has 10,000 cases and 58,102 events.
- There are only 2 paths in the process:
  - Normal: Registration -> Triage -> Doctor -> X-Ray -> Discharge (5,949 cases)
  - With rework: Registration -> Triage -> Doctor -> X-Ray -> Triage -> Doctor -> Discharge (4,051 cases)
- The biggest wait is between Doctor and X-Ray, around 27-28 minutes on average.
  Every patient goes through this step.
- Around 40% of patients go back to Triage after the X-Ray. These patients stay about
  115 minutes in total compared to 77 minutes for the normal path, so almost 38 minutes extra.

## Performance mining results

Average time between activities (from `performance_transition_metrics.csv`):

- Registration -> Triage: 10.0 min
- Triage -> Doctor: 19.3 min
- Doctor -> X-Ray: 27.5 min (slowest step, every patient goes through it)
- X-Ray -> Discharge: 20.0 min
- X-Ray -> Triage: 20.0 min (rework loop)
- Doctor -> Discharge: 20.0 min

Triage and Doctor handle 14,051 events each, compared with 10,000 for the other
activities, because of the rework loop after X-Ray.


## Suggestions

- Reduce the wait for X-Ray after the doctor visit, for example by booking the X-Ray
  as soon as the doctor asks for it.
- Check why so many patients go back to Triage after X-Ray. If the X-Ray report went
  straight to the doctor, the extra Triage visit could be avoided.


## BigQuery output tables

All tables are in `careflow_dataset` and are ready for Power BI:

- `pm_transition_metrics` - count and mean/median/min/max time for each transition
- `pm_variant_metrics` - case count, share and duration for each variant
- `pm_activity_metrics` - time from each activity to the next one
- `pm_process_graph_nodes` - activities with frequency and start/end flags
- `pm_conformance_cases` - fitness, deviations and conformance flag for each case
- `pm_conformance_scores` - fitness and precision (alignments and token replay)


## Conformance checking results

Reference pathway: Registration -> Triage -> Doctor -> X-Ray -> Discharge

- 59.49% of patient journeys follow the reference pathway exactly.
- 40.51% (4,051 cases) have a loop-back: Triage and Doctor again after X-Ray.
- Log fitness: 0.925 with alignments and 0.941 with token-based replay.
- Precision: 1.0 for both methods, so the model allows no extra behaviour.
