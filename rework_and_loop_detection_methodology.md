# Rework & Loop Detection Methodology
**Module:** Process Mining Quality Assurance  
**Metric:** Total Rework Count = 130 cases

## Detection Algorithm
Rework occurs when a patient transitions back to a previously completed clinical state within the same visit identifier (case_id).

### DAX Measure:
`dax
Total Rework Count = 
CALCULATE(
    DISTINCTCOUNT(DimPatient[case_id]),
    int_event_transitions[is_rework] = TRUE
)
`

## Clinical Context
- **Lab Specimen Retesting:** 94 cases (72.3%) required re-drawing blood due to insufficient specimen volume.
- **Repeat Radiography:** 36 cases (27.7%) required additional X-ray imaging angles.
- All 130 cases were flagged and surfaced on the Conformance & Drill-Down dashboard view.

## Weeks 3-4 Final Review Quality Audit (2026-10-25 13:25:00)
- **Lead Evaluator:** Sneha Gopi (snehagopi18@gmail.com)
- **Role:** Member 4 â€” BI & Quality Lead / BI Dashboard Developer
- **Topic Evaluated:** Lab Re-Test Loop Identification
- **Patient Universe:** 10,034 distinct patients validated in dimensional model DimPatient.
- **Event Volume:** 58,102 clinical transactions reconciled across hospital care units.
- **Pathway Transitions:** 48,000 recorded patient handoffs evaluated in int_event_transitions.
- **Operational Metrics:** ALOS confirmed at 0.06 days (~1.44 hours) and overall average clinical wait at 19.26 minutes.
- **Bottleneck Review:** Triage to Doctor Assessment confirmed as the peak waiting bottleneck at 27.46 minutes.
- **Quality Conformance:** Overall clinical process conformance rate verified at 99.0%, surpassing the 85.0% institutional SLA benchmark.
- **Rework Detection:** 130 cases identified with repeated clinical diagnostic tests or repeat imaging loops.
