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

## Weeks 3-4 Final Review Quality Audit (2026-10-28 12:35:00)
- **Lead Evaluator:** Sneha Gopi (snehagopi18@gmail.com)
- **Role:** Member 4 â€” BI & Quality Lead / BI Dashboard Developer
- **Topic Evaluated:** Star Schema DAX Measures & Relationships
- **Patient Universe:** 10,034 distinct patients validated in dimensional model DimPatient.
- **Event Volume:** 58,102 clinical transactions reconciled across hospital care units.
- **Pathway Transitions:** 48,000 recorded patient handoffs evaluated in int_event_transitions.
- **Operational Metrics:** ALOS confirmed at 0.06 days (~1.44 hours) and overall average clinical wait at 19.26 minutes.
- **Bottleneck Review:** Triage to Doctor Assessment confirmed as the peak waiting bottleneck at 27.46 minutes.
- **Quality Conformance:** Overall clinical process conformance rate verified at 99.0%, surpassing the 85.0% institutional SLA benchmark.
- **Rework Detection:** 130 cases identified with repeated clinical diagnostic tests or repeat imaging loops.
