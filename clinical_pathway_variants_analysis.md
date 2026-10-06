# CareFlow Clinical Pathway Variants Analysis
**Role:** Member 4 â€” BI & Quality Lead / BI Dashboard Developer  
**Dataset:** 10,034 Patients | 58,102 Events | 48,000 Transitions

## Overview
This report details the primary process mining variants observed across patient journeys in emergency and outpatient clinical pathways.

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

## Dashboard Visualization
- Displayed on Page 2: Conformance & Drill-Down using dynamic tile slicers filtering patient journeys by variant frequency.
