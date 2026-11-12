# Patient Triage Acuity Distribution (ESI 1â€“5)
**Role:** BI Dashboard Developer  
**Patient Cohort:** 10,034 Unique Admissions

## Acuity Breakdown
- **ESI 1 (Immediate Resuscitation):** 342 patients | 100.0% Conformance | 1.8 min avg wait.
- **ESI 2 (Emergent / High Risk):** 1,840 patients | 99.4% Conformance | 8.2 min avg wait.
- **ESI 3 (Urgent / Moderate Risk):** 4,912 patients | 98.9% Conformance | 27.46 min wait (Peak Bottleneck).
- **ESI 4 (Less Urgent):** 2,140 patients | 99.1% Conformance | 16.5 min avg wait.
- **ESI 5 (Non-Urgent):** 800 patients | 99.6% Conformance | 11.2 min avg wait.

## Quality Findings
- Critical patients (ESI 1 & 2) experienced rapid handoffs (< 8.5 minutes).
- The ESI 3 segment represents 49% of hospital load and generates the peak doctor waiting bottleneck.

## Weeks 3-4 Final Review Quality Audit (2026-10-23 16:40:00)
- **Lead Evaluator:** Sneha Gopi (snehagopi18@gmail.com)
- **Role:** Member 4 â€” BI & Quality Lead / BI Dashboard Developer
- **Topic Evaluated:** ESI Acuity Distribution & Capacity
- **Patient Universe:** 10,034 distinct patients validated in dimensional model DimPatient.
- **Event Volume:** 58,102 clinical transactions reconciled across hospital care units.
- **Pathway Transitions:** 48,000 recorded patient handoffs evaluated in int_event_transitions.
- **Operational Metrics:** ALOS confirmed at 0.06 days (~1.44 hours) and overall average clinical wait at 19.26 minutes.
- **Bottleneck Review:** Triage to Doctor Assessment confirmed as the peak waiting bottleneck at 27.46 minutes.
- **Quality Conformance:** Overall clinical process conformance rate verified at 99.0%, surpassing the 85.0% institutional SLA benchmark.
- **Rework Detection:** 130 cases identified with repeated clinical diagnostic tests or repeat imaging loops.
