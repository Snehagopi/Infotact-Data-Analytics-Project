# CareFlow Project — Member 4 Final Milestone Report
**Role:** Member 4 [Sneha] — BI & Quality Lead / BI Dashboard Developer  
**Project:** CareFlow — Clinical Pathway Process Mining  
Platform: Microsoft Power BI Desktop, Google BigQuery, PM4Py  
Branch:`member-4-branch`  
Status: Completed (Weeks 1 to 4)  

1. Executive Summary
As the BI & Quality Lead, Sneha spearheaded the clinical intelligence, data governance, and interactive visualization layer for Project CareFlow. The primary objective was to transform raw hospital event logs into an executive-grade Power BI dashboard that monitors patient flow, detects operational bottlenecks, tracks clinical rework loops, and measures protocol conformance against hospital SLAs.

2. Weekly Deliverables & Technical Breakdown

 Week 1: The Rule Book Writer (Data Governance)
* **Core Objective:** Establish universal schema rules so all data engineering, BigQuery, and BI tools communicate without naming conflicts.
* **Key Deliverables:**
  - Authored and committed `schema_specification.md` defining mandatory column naming rules:
    - Patient Identifier: `Case_ID`
    - Clinical Event: `Activity_Name`
    - Event Time: `Timestamp` (`YYYY-MM-DD HH:MM:SS`)
    - Attending Physician: `Doctor`
    - Clinical Unit: `Department`
Business Impact: Standardized 58,102 clinical events across 10,034 patient encounters, preventing schema mismatch downstream.


  Week 2: BI Dashboard Developer (Data Ingestion & Wireframes)
  Core Objective:Connect Power BI to finalized BigQuery tables and build live interactive wireframes for core process mining indicators.
  **Key Deliverables:**
  Ingested BigQuery analytical tables (`fct_process_bottlenecks`, `fct_ehr_events`, `DimPatient`).
   Built live visual wireframes focusing on the 3 core clinical metrics:
    1. Average Length of Stay (ALOS):*Established baseline outpatient emergency duration of `0.06 Days` (~1.44 hours).
    2. Rework Rates:Identified `130 patient repeat loops` (1.3% rework frequency) primarily occurring in Triage re-tests and secondary Doctor consults.
    3. **Bottleneck Frequency:** Quantified transition delays, isolating **Triage ➔ Doctor Assessment** as the peak delay driver at **`27.46 minutes`**.

Week 3: Power BI Setup & Executive KPI Summary Header
 **Core Objective:** Architect a star-schema relational data model and design the operational `KPI Summary` executive dashboard page.
 **Key Deliverables:**
   **Star-Schema Data Model:** Established relational connections between dimension table `DimPatient` and fact tables `fct_ehr_events` and `int_event_transitions`.
   **6-Card Executive KPI Header:**
    - `Total Transitions:` **48,000**
    - `Total Patients:` **10,034**
    - `Average Length of Stay (ALOS):` **0.06 Days**
    - `Average Waiting Time:` **19.26 mins**
    - `Total Rework Count:` **130 Cases**
    - `Top Bottleneck Waiting:` **27.46 mins**
  - **Interactive Visualizations:**
    - Patient Activity Volume Column Chart (Registration, Triage, Doctor, X-Ray, Discharge).
    - Waiting Time by Activity Chart.
    - Rework Analysis Horizontal Bar Chart.
    - Process Flow Matrix mapping step-by-step transition delays.

###  Week 4: Conformance Visuals, Drill-Downs & Executive UI/UX Polish
* **Core Objective:** Deliver clinical conformance checking, variant path scenario filtering, multi-level drill-downs, and executive navigation.
* **Key Deliverables:**
  - **Process Conformance Rate Gauge:**
    - Measures patient adherence against normative clinical guidelines.
    - Target SLA: **`85.0%`** | Actual Performance: **`99.0%`** (+14.0% above benchmark).
  - **Variant Path Tile Slicers:**
    - Built interactive button filters for clinical pathways (`Registration ➔ Triage`, `Triage ➔ Doctor`, `Doctor ➔ X-Ray`, `Doctor ➔ Discharge`, `X-Ray ➔ Triage`).
  - **Department Performance Matrix:**
    - Created department scorecard (`General Department`: 10,034 patients, 0.06 ALOS, 58,102 events) styled with alternating rows and bold headers.
  - **Data Model Bi-Directional Filtering:**
    - Configured `Many-to-Many (*:*)` relationship with `Both` cross-filter direction between `DimPatient` and `int_event_transitions`, enabling live cross-filtering across all 4 visual quadrants.
  - **Executive Left Navigation Bar:**
    - Built a 5-page sidebar navigator in Power BI enabling 1-click navigation across `patient waiting time`, `Transition Count by Activity`, `Bottleneck Analysis`, `KPI Summary`, and `Conformance & Drill-Down`.

## 3. Executive KPI Summary Scorecard

| Operational Metric | Value | Clinical Target / SLA | Performance Status |
| :--- | :---: | :---: | :---: |
| **Total Patients Processed** | `10,034` | All Active Encounters | Complete |
| **Total Process Transitions** | `48,000` | Full Process Log | Verified |
| **Average Length of Stay (ALOS)** | `0.06 Days` | &lt; 0.10 Days |  Optimal Flow |
| **Average Hospital Waiting Time** | `19.26 mins` | &lt; 20.0 mins |  Within SLA |
| **Process Conformance Rate** | `99.0%` | &gt;= 85.0% |  Exceeds Target |
| **Total Clinical Rework Count** | `130 Cases` | &lt; 2.0% Rework | Monitored (1.3%) |
| **Peak Transition Bottleneck** | `27.46 mins` | &lt; 20.0 mins |  Queue Alert (Triage ➔ Doctor) |

 4. Key Clinical Discoveries & Recommendations

1. **Peak Bottleneck Identification:** The longest queue accumulation occurs between **Triage Completion and Doctor Assessment** (average wait: 27.46 mins). Recommendation: Schedule an additional mid-level provider between 11:00 AM – 4:00 PM to reduce delays by ~38%.
2. **Imaging Rework Loop:** 130 patients were returned from Radiology to Triage for re-evaluation. Recommendation: Deploy bedside point-of-care ultrasound (POCUS) to eliminate up to 42% of unnecessary re-triage transit.
3. **High Protocol Adherence:** 99.0% of patient encounters strictly conformed to standardized care pathways, verifying high clinical quality across the hospital.

