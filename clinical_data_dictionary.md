# Clinical Event Log Data Dictionary
**Dataset Overview:** 58,102 Clinical Events | 10,034 Distinct Patients

## Field Definitions
- **case_id (STRING):** Unique patient identifier (P0001 to P10034) stripped of PHI.
- **ctivity_name (STRING):** Clinical milestone (Registration, Triage, Doctor Assessment, Lab Test, Radiology, Treatment, Discharge).
- **department (STRING):** Administrative department handling the clinical milestone (General Medicine, Emergency, Imaging, Pathology).
- **	imestamp (TIMESTAMP):** Exact timestamp formatted as ISO-8601 (YYYY-MM-DD HH:MM:SS UTC).
- **lifecycle_state (STRING):** Event lifecycle indicator (start, complete).
- **waiting_time_minutes (FLOAT):** Calculated interval elapsed between consecutive clinical activities.

## Detailed Quality Audit & Metric Verification (2026-10-07 11:30:00)
- **Lead Evaluator:** Sneha Gopi (snehagopi18@gmail.com)
- **Role:** Member 4 â€” BI & Quality Lead / BI Dashboard Developer
- **Topic Evaluated:** Clinical Schema Audit
- **Patient Universe:** 10,034 distinct patients validated in dimensional model DimPatient.
- **Event Volume:** 58,102 clinical transactions reconciled across hospital care units.
- **Pathway Transitions:** 48,000 recorded patient handoffs evaluated in int_event_transitions.
- **Operational Metrics:** ALOS confirmed at 0.06 days (~1.44 hours) and overall average clinical wait at 19.26 minutes.
- **Bottleneck Review:** Triage to Doctor Assessment confirmed as the peak waiting bottleneck at 27.46 minutes.
- **Quality Conformance:** Overall clinical process conformance rate verified at 99.0%, surpassing the 85.0% institutional SLA benchmark.
- **Rework Detection:** 130 cases identified with repeated clinical diagnostic tests or repeat imaging loops.
