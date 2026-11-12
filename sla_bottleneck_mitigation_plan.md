# CareFlow SLA & Clinical Bottleneck Mitigation Plan
**Prepared by:** Sneha Gopi (BI & Quality Lead)  
**Target:** Reduce peak waiting times below the 20-minute threshold

## Bottleneck Findings
- **Peak Stage:** Doctor Assessment wait time stands at 27.46 minutes (Target: < 20.0 minutes).
- **Average Overall Wait:** 19.26 minutes across all 10,034 patient encounters.
- **ALOS (Average Length of Stay):** Maintained efficiently at 0.06 days (~1.44 hours).

## Recommendations
1. **Dynamic Shift Balancing:** Reallocate attending physicians from Low-Acuity Triage during peak intake windows.
2. **Direct Lab Order Entry:** Allow emergency triage nurses to pre-order standard electrolyte and CBC panels before initial doctor evaluation.
3. **Automated Escalation Triggers:** Configure Power BI alert notifications when waiting time exceeds 25 minutes.

## Weeks 3-4 Final Review Quality Audit (2026-10-21 10:15:00)
- **Lead Evaluator:** Sneha Gopi (snehagopi18@gmail.com)
- **Role:** Member 4 â€” BI & Quality Lead / BI Dashboard Developer
- **Topic Evaluated:** Doctor Assessment SLA Mitigation
- **Patient Universe:** 10,034 distinct patients validated in dimensional model DimPatient.
- **Event Volume:** 58,102 clinical transactions reconciled across hospital care units.
- **Pathway Transitions:** 48,000 recorded patient handoffs evaluated in int_event_transitions.
- **Operational Metrics:** ALOS confirmed at 0.06 days (~1.44 hours) and overall average clinical wait at 19.26 minutes.
- **Bottleneck Review:** Triage to Doctor Assessment confirmed as the peak waiting bottleneck at 27.46 minutes.
- **Quality Conformance:** Overall clinical process conformance rate verified at 99.0%, surpassing the 85.0% institutional SLA benchmark.
- **Rework Detection:** 130 cases identified with repeated clinical diagnostic tests or repeat imaging loops.
