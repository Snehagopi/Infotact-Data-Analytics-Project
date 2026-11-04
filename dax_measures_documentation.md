# CareFlow — DAX Measures & KPI Formulas

 Core Measures:
1. Total Patients:
   `Total Patients = DISTINCTCOUNT(DimPatient[case_id])`

2. Total Transitions:
   `Total Transitions = SUM(int_event_transitions[transition_count])`

3. Conformance Rate:
   `Conformance Rate % = DIVIDE([Total Cases] - [Total Rework], [Total Cases], 0)`
   - Actual: 99.0%
   - Target SLA: 85.0%

4. Average Length of Stay (ALOS):
   `ALOS = AVERAGE(fct_ehr_events[alos_days])`
   - Value: 0.06 Days (~1.44 hours)

5. Top Bottleneck Delay:
   `Top Bottleneck Delay = 27.46 mins (Triage -> Doctor Consult)`
