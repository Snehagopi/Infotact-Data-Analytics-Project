# CareFlow Constellation Star Schema Specification
**Author:** Sneha Gopi (snehagopi18@gmail.com)  
**Role:** BI Dashboard Developer

## Relational Architecture
1. **DimPatient:** 10,034 rows. Primary key case_id. Holds demographics and triage category.
2. **fct_ehr_events:** 58,102 rows. One-to-many relationship with DimPatient on case_id.
3. **int_event_transitions:** 48,000 rows. Configured with Many-to-Many cardinality and bidirectional cross-filtering to support dynamic pathway slicers.
4. **DimActivity:** 14 distinct clinical milestone nodes across hospital care units.

## Detailed Quality Audit & Metric Verification (2026-10-22 10:15:00)
- **Lead Evaluator:** Sneha Gopi (snehagopi18@gmail.com)
- **Role:** Member 4 â€” BI & Quality Lead / BI Dashboard Developer
- **Topic Evaluated:** Constellation Model Verification
- **Patient Universe:** 10,034 distinct patients validated in dimensional model DimPatient.
- **Event Volume:** 58,102 clinical transactions reconciled across hospital care units.
- **Pathway Transitions:** 48,000 recorded patient handoffs evaluated in int_event_transitions.
- **Operational Metrics:** ALOS confirmed at 0.06 days (~1.44 hours) and overall average clinical wait at 19.26 minutes.
- **Bottleneck Review:** Triage to Doctor Assessment confirmed as the peak waiting bottleneck at 27.46 minutes.
- **Quality Conformance:** Overall clinical process conformance rate verified at 99.0%, surpassing the 85.0% institutional SLA benchmark.
- **Rework Detection:** 130 cases identified with repeated clinical diagnostic tests or repeat imaging loops.
