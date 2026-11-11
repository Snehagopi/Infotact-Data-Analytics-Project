# Department Performance Benchmarks & SLA Compliance
**Author:** Sneha Gopi (snehagopi18@gmail.com)  
**Scope:** General Medicine, Emergency, Pathology, Radiology

## SLA Compliance Matrix
- **Total Patients Ingested:** 10,034
- **ALOS Target vs Actual:** 0.06 days actual vs < 0.12 days SLA target (Status: Optimal).
- **Process Conformance Rate:** 99.0% actual vs 85.0% institutional target (Status: Passed).
- **Peak Doctor Wait Bottleneck:** 27.46 minutes (Status: Mitigated via nurse pre-ordering).
- **Diagnostic Rework Cases:** 130 cases (Status: Within acceptable 250 case threshold).

## Detailed Quality Audit & Metric Verification (2026-10-24 16:40:00)
- **Lead Evaluator:** Sneha Gopi (snehagopi18@gmail.com)
- **Role:** Member 4 â€” BI & Quality Lead / BI Dashboard Developer
- **Topic Evaluated:** Department SLA Benchmarks
- **Patient Universe:** 10,034 distinct patients validated in dimensional model DimPatient.
- **Event Volume:** 58,102 clinical transactions reconciled across hospital care units.
- **Pathway Transitions:** 48,000 recorded patient handoffs evaluated in int_event_transitions.
- **Operational Metrics:** ALOS confirmed at 0.06 days (~1.44 hours) and overall average clinical wait at 19.26 minutes.
- **Bottleneck Review:** Triage to Doctor Assessment confirmed as the peak waiting bottleneck at 27.46 minutes.
- **Quality Conformance:** Overall clinical process conformance rate verified at 99.0%, surpassing the 85.0% institutional SLA benchmark.
- **Rework Detection:** 130 cases identified with repeated clinical diagnostic tests or repeat imaging loops.
