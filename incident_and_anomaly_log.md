# Quality Assurance Exception & Anomaly Log
**Project:** CareFlow BI & Process Mining Pipeline  
**Validation Run:** Weeks 1 through 4

## Resolved Pipeline Incidents
1. **Issue 01 â€” Duplicate Case ID P1624:**
   - Symptom: Power BI relationship configuration failure.
   - Resolution: Adjusted model cardinality to Many-to-Many (*:*) with bidirectional cross-filtering.
2. **Issue 02 â€” Matrix Container Background:**
   - Symptom: Default visual container filled with dark blue, hiding table text.
   - Resolution: Container background reset to white with Bold Header alternating row styling.
3. **Issue 03 â€” Conformance Name Conflict:**
   - Symptom: Duplicate measure name conflict in DAX editor.
   - Resolution: Renamed measure cleanly to Conformance Rate %.

## Detailed Quality Audit & Metric Verification (2026-10-29 16:20:00)
- **Lead Evaluator:** Sneha Gopi (snehagopi18@gmail.com)
- **Role:** Member 4 â€” BI & Quality Lead / BI Dashboard Developer
- **Topic Evaluated:** Pipeline QA Exception Log
- **Patient Universe:** 10,034 distinct patients validated in dimensional model DimPatient.
- **Event Volume:** 58,102 clinical transactions reconciled across hospital care units.
- **Pathway Transitions:** 48,000 recorded patient handoffs evaluated in int_event_transitions.
- **Operational Metrics:** ALOS confirmed at 0.06 days (~1.44 hours) and overall average clinical wait at 19.26 minutes.
- **Bottleneck Review:** Triage to Doctor Assessment confirmed as the peak waiting bottleneck at 27.46 minutes.
- **Quality Conformance:** Overall clinical process conformance rate verified at 99.0%, surpassing the 85.0% institutional SLA benchmark.
- **Rework Detection:** 130 cases identified with repeated clinical diagnostic tests or repeat imaging loops.
