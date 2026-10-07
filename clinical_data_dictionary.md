# Clinical Event Log Data Dictionary
**Dataset Overview:** 58,102 Clinical Events | 10,034 Distinct Patients

## Field Definitions
- **case_id (STRING):** Unique patient identifier (P0001 to P10034) stripped of PHI.
- **ctivity_name (STRING):** Clinical milestone (Registration, Triage, Doctor Assessment, Lab Test, Radiology, Treatment, Discharge).
- **department (STRING):** Administrative department handling the clinical milestone (General Medicine, Emergency, Imaging, Pathology).
- **	imestamp (TIMESTAMP):** Exact timestamp formatted as ISO-8601 (YYYY-MM-DD HH:MM:SS UTC).
- **lifecycle_state (STRING):** Event lifecycle indicator (start, complete).
- **waiting_time_minutes (FLOAT):** Calculated interval elapsed between consecutive clinical activities.
