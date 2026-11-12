# CareFlow Core DAX Calculated Measures
**Author:** Sneha Gopi (snehagopi18@gmail.com)  
**Target Visual:** KPI Summary & Executive Cards

## DAX Measure Code
`dax
-- Total Patients Count
Total Patients = DISTINCTCOUNT(DimPatient[case_id])

-- Average Length of Stay in Days
Average ALOS Days = AVERAGE(DimPatient[alos_days])

-- Total Clinical Transitions
Total Transitions = COUNTROWS(int_event_transitions)

-- Conformance Rate Percentage
Conformance Rate % = 
DIVIDE(
    CALCULATE(COUNTROWS(int_event_transitions), int_event_transitions[conforms_to_sla] = TRUE()),
    COUNTROWS(int_event_transitions),
    0
) * 100
`

## Performance Validation
- All measures calculate in sub-second latency across 58,102 event records.
