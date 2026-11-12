# Power BI Data Gateway & Refresh Schedule
**Author:** Sneha Gopi (snehagopi18@gmail.com)  
**Dashboard:** CareFlow_Dashboard.pbix  
**Refresh Window:** Scheduled incremental refresh every 4 hours

## Gateway Architecture
- Ingestion mode: Import mode for dimensional tables (DimPatient, DimActivity) and DirectQuery for live event stream (fct_ehr_events).
- Data cache response: Average visual render latency measured under 450 ms across 58,102 clinical records.
- Partitioning: Automated archiving preserves 48,000 transition historical logs while querying active day-of-care cases.

## Detailed Quality Audit & Metric Verification (2026-10-20 14:30:00)
- **Lead Evaluator:** Sneha Gopi (snehagopi18@gmail.com)
- **Role:** Member 4 â€” BI & Quality Lead / BI Dashboard Developer
- **Topic Evaluated:** Gateway Refresh Partitioning
- **Patient Universe:** 10,034 distinct patients validated in dimensional model DimPatient.
- **Event Volume:** 58,102 clinical transactions reconciled across hospital care units.
- **Pathway Transitions:** 48,000 recorded patient handoffs evaluated in int_event_transitions.
- **Operational Metrics:** ALOS confirmed at 0.06 days (~1.44 hours) and overall average clinical wait at 19.26 minutes.
- **Bottleneck Review:** Triage to Doctor Assessment confirmed as the peak waiting bottleneck at 27.46 minutes.
- **Quality Conformance:** Overall clinical process conformance rate verified at 99.0%, surpassing the 85.0% institutional SLA benchmark.
- **Rework Detection:** 130 cases identified with repeated clinical diagnostic tests or repeat imaging loops.
