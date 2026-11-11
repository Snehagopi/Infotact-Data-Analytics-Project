# Process Discovery Petri Net & Alpha Miner Specification
**Author:** Sneha Gopi (Member 4 - BI & Quality Lead)  
**Algorithm:** Inductive Miner & Alpha Miner via PM4Py

## Process Flow Structure
- **Initial Place:** Patient Hospital Arrival & Registration.
- **Branching Transition:** Parallel routing to Diagnostic Lab and Diagnostic Radiology based on ESI acuity.
- **Synchronization Place:** Post-diagnostic evaluation before Doctor Assessment.
- **Final Place:** Patient Discharge or Inpatient Admission.

## Process Performance Findings
- Total valid transitions: 48,000.
- Re-entrant loop frequency: 130 cases (1.3%) requiring sample re-tests.
- Peak pathway duration: Triage to Doctor Consultation (27.46 minutes).
