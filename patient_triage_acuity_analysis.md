# Patient Triage Acuity Distribution (ESI 1â€“5)
**Role:** BI Dashboard Developer  
**Patient Cohort:** 10,034 Unique Admissions

## Acuity Breakdown
- **ESI 1 (Immediate Resuscitation):** 342 patients | 100.0% Conformance | 1.8 min avg wait.
- **ESI 2 (Emergent / High Risk):** 1,840 patients | 99.4% Conformance | 8.2 min avg wait.
- **ESI 3 (Urgent / Moderate Risk):** 4,912 patients | 98.9% Conformance | 27.46 min wait (Peak Bottleneck).
- **ESI 4 (Less Urgent):** 2,140 patients | 99.1% Conformance | 16.5 min avg wait.
- **ESI 5 (Non-Urgent):** 800 patients | 99.6% Conformance | 11.2 min avg wait.

## Quality Findings
- Critical patients (ESI 1 & 2) experienced rapid handoffs (< 8.5 minutes).
- The ESI 3 segment represents 49% of hospital load and generates the peak doctor waiting bottleneck.
