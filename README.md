CareFlow: Clinical Pathway Process Mining for Hospital Operations

1. Project Overview

CareFlow is a healthcare process analytics project that uses process mining to understand patient journeys in a hospital's Emergency Room (ER). The project aims to identify repeated activities, waiting-time bottlenecks, and deviations in clinical pathways.

2. Problem Statement

Hospital administrators often know the average ER waiting time but may not know exactly where patients experience delays. CareFlow analyzes patient event data to identify bottlenecks and understand actual patient journeys.

3. Project Objectives

- Generate synthetic hospital event data.
- Validate patient records and timestamps.
- Analyze activity transitions and waiting times.
- Identify repeated hospital activities.
- Check patient journey conformance.
- Identify operational bottlenecks.

4. Tools and Technologies

- Python
- Pandas
- Jupyter Notebook
- BigQuery
- dbt
- PM4Py
- Power BI
- GitHub

5. Dataset Details

- Unique patients: 10,000
- Total events: 58,102
- Main columns: Case_ID, Activity_Name, Timestamp
- Activities: Registration, Triage, Doctor, X-Ray, Discharge

6. Validation Results

- Missing values: 0
- Duplicate records: 0
- Repeated activity records: 8,102
- Conforming patient journeys: 5,949
- Non-conforming patient journeys: 4,051

7. Bottleneck Analysis

The longest average transition in the analyzed results was Doctor to X-Ray, approximately 27.46 minutes.

This is elapsed time between activity timestamps and should not automatically be interpreted as pure waiting time.

8. Conclusion

CareFlow demonstrates how process mining and data analytics can help understand hospital patient journeys, identify operational bottlenecks, and support improvements in healthcare operations.

9. Team Members

- Pardhu – Simulation Engineer and Project Lead
- Rohan – Data Warehouse and dbt Engineer
- Ridhy – Process Mining Engineer
- Sneha – BI and Quality Lead
