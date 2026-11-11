# Transition Waiting Time Distribution Analysis
**Cohort:** 10,034 Patients | 48,000 Transitions

## Stage Distribution Breakdown
1. **Registration -> Triage:** Median wait = 4.2 minutes (Standard distribution).
2. **Triage -> Doctor Assessment:** Median wait = 27.46 minutes (Positively skewed; peak hospital bottleneck).
3. **Doctor Assessment -> Treatment:** Median wait = 14.1 minutes (Acceptable SLA range).
4. **Treatment -> Discharge:** Median wait = 8.5 minutes (Rapid clearing).

## Aggregate Metrics
- Mean Waiting Time: 19.26 minutes.
- Peak Waiting Time: 27.46 minutes.

## Detailed Quality Audit & Metric Verification (2026-10-15 12:10:00)
- **Lead Evaluator:** Sneha Gopi (snehagopi18@gmail.com)
- **Role:** Member 4 â€” BI & Quality Lead / BI Dashboard Developer
- **Topic Evaluated:** Transit Dwell Time Distribution
- **Patient Universe:** 10,034 distinct patients validated in dimensional model DimPatient.
- **Event Volume:** 58,102 clinical transactions reconciled across hospital care units.
- **Pathway Transitions:** 48,000 recorded patient handoffs evaluated in int_event_transitions.
- **Operational Metrics:** ALOS confirmed at 0.06 days (~1.44 hours) and overall average clinical wait at 19.26 minutes.
- **Bottleneck Review:** Triage to Doctor Assessment confirmed as the peak waiting bottleneck at 27.46 minutes.
- **Quality Conformance:** Overall clinical process conformance rate verified at 99.0%, surpassing the 85.0% institutional SLA benchmark.
- **Rework Detection:** 130 cases identified with repeated clinical diagnostic tests or repeat imaging loops.
