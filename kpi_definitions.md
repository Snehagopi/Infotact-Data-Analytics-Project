# CareFlow KPI Definitions

## 1. Average Length of Stay (ALOS)

**Purpose:** Measure the average time patients spend in the defined hospital process.

**Calculation:**

ALOS = Total time spent across completed patient cases / Number of completed patient cases

**Required data:**
- Case ID
- Activity
- Timestamp

**Note:** The starting and ending activities must be defined consistently before calculating this metric.

## 2. Rework Rate

**Purpose:** Identify how often patient cases repeat an activity or process step.

**Calculation:**

Rework Rate (%) = (Number of patient cases with repeated activities / Total number of patient cases) × 100

**Required data:**
- Case ID
- Activity
- Timestamp

**Note:** Repeated activities must be identified within the same patient case.

## 3. Bottleneck Frequency

**Purpose:** Identify activities or process steps frequently associated with delays.

**Calculation:**

Bottleneck Frequency = Number of cases or occurrences meeting the defined bottleneck criteria for an activity.

**Required data:**
- Case ID
- Activity
- Timestamp
- Process mining results, when available

**Note:** The team must define the delay threshold or bottleneck criteria before calculating this metric.

## 4. Dashboard Usage

These KPIs will help hospital teams understand patient flow, repeated activities, and potential delays. Final calculations will be validated against the team's processed data and process mining results.
