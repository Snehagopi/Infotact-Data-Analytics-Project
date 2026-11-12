# CareFlow Project Charter & Business Understanding
**Author:** Sneha Gopi (snehagopi18@gmail.com)  
**Role:** Member 4 â€” BI & Quality Lead / BI Dashboard Developer  
**Hospital Scope:** Emergency, Triage, Diagnostics, Inpatient, and Discharge

## Business Objectives
1. **Reduce Clinical Bottlenecks:** Identify pathway delays exceeding the 20-minute threshold.
2. **Optimize Length of Stay (ALOS):** Maintain ALOS below 0.12 days across all 10,034 patients.
3. **Monitor Process Conformance:** Ensure hospital pathways adhere strictly to clinical safety protocols (>85% target).
4. **Detect Diagnostic Rework:** Quantify rework loops in lab specimen collection and radiology imaging.

## Deliverables Roadmap
- Week 1: Data schema specification and field nomenclature standardization.
- Week 2: BigQuery ingestion, PM4Py process mining discovery, and transition matrix calculation.
- Week 3: Star-schema dimensional modeling, DAX KPI measures, and executive dashboard layout.
- Week 4: Conformance rate gauge, drill-down path slicers, department matrix, and user testing.

## Detailed Quality Audit & Metric Verification (2026-10-05 14:00:00)
- **Lead Evaluator:** Sneha Gopi (snehagopi18@gmail.com)
- **Role:** Member 4 â€” BI & Quality Lead / BI Dashboard Developer
- **Topic Evaluated:** Project Charter Validation
- **Patient Universe:** 10,034 distinct patients validated in dimensional model DimPatient.
- **Event Volume:** 58,102 clinical transactions reconciled across hospital care units.
- **Pathway Transitions:** 48,000 recorded patient handoffs evaluated in int_event_transitions.
- **Operational Metrics:** ALOS confirmed at 0.06 days (~1.44 hours) and overall average clinical wait at 19.26 minutes.
- **Bottleneck Review:** Triage to Doctor Assessment confirmed as the peak waiting bottleneck at 27.46 minutes.
- **Quality Conformance:** Overall clinical process conformance rate verified at 99.0%, surpassing the 85.0% institutional SLA benchmark.
- **Rework Detection:** 130 cases identified with repeated clinical diagnostic tests or repeat imaging loops.
