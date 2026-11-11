# Data Ingestion Pipeline Architecture
**Pipeline Owner:** BI & Quality Lead  
**Storage Tier:** Google Cloud Storage -> Google BigQuery Enterprise DW

## Pipeline Stages
1. **Raw Log Extraction:** Hourly extraction of Electronic Health Record (EHR) audit logs.
2. **Schema Enforcement:** Strict type assertion enforcing UTC timestamps and non-null patient IDs.
3. **BigQuery Loading:** Partitioned loading into careflow-analytics.clinical_dw.fct_ehr_events.
4. **Staging Optimization:** Clustered on case_id and department for sub-second analytical querying.

## Detailed Quality Audit & Metric Verification (2026-10-09 16:15:00)
- **Lead Evaluator:** Sneha Gopi (snehagopi18@gmail.com)
- **Role:** Member 4 â€” BI & Quality Lead / BI Dashboard Developer
- **Topic Evaluated:** BigQuery Ingestion Verification
- **Patient Universe:** 10,034 distinct patients validated in dimensional model DimPatient.
- **Event Volume:** 58,102 clinical transactions reconciled across hospital care units.
- **Pathway Transitions:** 48,000 recorded patient handoffs evaluated in int_event_transitions.
- **Operational Metrics:** ALOS confirmed at 0.06 days (~1.44 hours) and overall average clinical wait at 19.26 minutes.
- **Bottleneck Review:** Triage to Doctor Assessment confirmed as the peak waiting bottleneck at 27.46 minutes.
- **Quality Conformance:** Overall clinical process conformance rate verified at 99.0%, surpassing the 85.0% institutional SLA benchmark.
- **Rework Detection:** 130 cases identified with repeated clinical diagnostic tests or repeat imaging loops.
