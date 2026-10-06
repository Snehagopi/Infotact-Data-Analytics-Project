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
