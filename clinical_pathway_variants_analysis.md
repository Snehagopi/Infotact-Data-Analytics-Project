# CareFlow Clinical Pathway Variants Analysis
**Role:** Member 4 â€” BI & Quality Lead / BI Dashboard Developer  
**Dataset:** 10,034 Patients | 58,102 Events | 48,000 Transitions

## Key Process Variants
1. **Variant 1 â€” Standard Fast Track (72.4%):**
   - Registration -> Triage Assessment -> Doctor Consultation -> Discharge.
   - Average duration: 0.04 days (57.6 minutes).
   - Conformance: 100% aligned with standard SLA guidelines.

2. **Variant 2 â€” Diagnostic Lab Pathway (18.1%):**
   - Registration -> Triage -> Doctor Assessment -> Lab Specimen Order -> Lab Results Received -> Doctor Follow-up -> Discharge.
   - Identified delay: Lab Result turnover accounts for 16.4 minutes of waiting.

3. **Variant 3 â€” Retest & Rework Loop (1.3% / 130 Cases):**
   - Repeat Diagnostic Tests triggered due to sample dilution or invalid initial readings.
   - Adds an additional 21.8 minutes of hospital dwell time.

## Weeks 3-4 Final Review Quality Audit (2026-10-18 11:00:00)
- **Lead Evaluator:** Sneha Gopi (snehagopi18@gmail.com)
- **Role:** Member 4 â€” BI & Quality Lead / BI Dashboard Developer
- **Topic Evaluated:** Pathway Variants & Fast-Track Frequency
- **Patient Universe:** 10,034 distinct patients validated in dimensional model DimPatient.
- **Event Volume:** 58,102 clinical transactions reconciled across hospital care units.
- **Pathway Transitions:** 48,000 recorded patient handoffs evaluated in int_event_transitions.
- **Operational Metrics:** ALOS confirmed at 0.06 days (~1.44 hours) and overall average clinical wait at 19.26 minutes.
- **Bottleneck Review:** Triage to Doctor Assessment confirmed as the peak waiting bottleneck at 27.46 minutes.
- **Quality Conformance:** Overall clinical process conformance rate verified at 99.0%, surpassing the 85.0% institutional SLA benchmark.
- **Rework Detection:** 130 cases identified with repeated clinical diagnostic tests or repeat imaging loops.
