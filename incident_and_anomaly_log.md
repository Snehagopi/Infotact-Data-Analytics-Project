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
