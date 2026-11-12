# CareFlow Data Limitations

## 1. Current Data
The current dashboard uses the `transition_waiting_times` table, which contains:
- Activity_Name
- Next_Activity
- transition_count
- average_wait_minutes
- median_wait_minutes

## 2. Metrics Supported
The available data supports:
- Transition counts between activities
- Average waiting time by activity
- Median waiting time by activity

## 3. Metrics Requiring Additional Data

### Average Length of Stay (ALOS)
ALOS cannot be accurately calculated from the current transition summary alone. Patient-level arrival and discharge timestamps are required.

### True Rework Rate
A reliable patient-level rework rate cannot be calculated from the current summary alone. Patient identifiers and event sequences are needed to identify repeated activities for each patient.

### Patient-Level Analysis
The current summary does not provide sufficient patient-level detail to reconstruct each patient's complete journey.

## 4. Recommendations
- Obtain the appropriate patient-level event data when available.
- Validate metric definitions before adding new KPIs.
- Compare dashboard results against the source data.
- Update the dashboard when validated data becomes available.

**Note:** These limitations describe the currently available transition summary. Reassess them if the source data or table structure changes.
