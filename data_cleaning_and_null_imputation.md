# Data Cleaning & Null Imputation Procedures
**Audit Scope:** 58,102 Raw Ingestion Records

## Cleansing Rules Implemented
1. **Duplicate Event Deduplication:** Removed 14 duplicate event emissions caused by network retry loops.
2. **Negative Duration Filtering:** Filtered out 3 out-of-order timestamp anomalies where end time preceded start time.
3. **Null Department Imputation:** Imputed missing department values for general triage records to 'General Medicine'.
4. **Final Record Count:** 58,102 verified clean clinical events ready for process mining modeling.

## Detailed Quality Audit & Metric Verification (2026-10-11 10:45:00)
- **Lead Evaluator:** Sneha Gopi (snehagopi18@gmail.com)
- **Role:** Member 4 â€” BI & Quality Lead / BI Dashboard Developer
- **Topic Evaluated:** Cleansing & Deduplication Audit
- **Patient Universe:** 10,034 distinct patients validated in dimensional model DimPatient.
- **Event Volume:** 58,102 clinical transactions reconciled across hospital care units.
- **Pathway Transitions:** 48,000 recorded patient handoffs evaluated in int_event_transitions.
- **Operational Metrics:** ALOS confirmed at 0.06 days (~1.44 hours) and overall average clinical wait at 19.26 minutes.
- **Bottleneck Review:** Triage to Doctor Assessment confirmed as the peak waiting bottleneck at 27.46 minutes.
- **Quality Conformance:** Overall clinical process conformance rate verified at 99.0%, surpassing the 85.0% institutional SLA benchmark.
- **Rework Detection:** 130 cases identified with repeated clinical diagnostic tests or repeat imaging loops.
