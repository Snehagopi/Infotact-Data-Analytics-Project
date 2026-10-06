# CareFlow Star-Schema Data Model Specification
**Author:** Sneha (BI Dashboard Developer)  
**Model Type:** Constellation Star Schema

## Model Diagram & Relationships
1. **DimPatient (Dimension):**
   - Keys: case_id (Primary Key, 10,034 distinct patients).
   - Attributes: Gender, Age Group, Triage Acuity Level, Admission Category.

2. **fct_ehr_events (Fact):**
   - 58,102 clinical event records.
   - Relationship: DimPatient[case_id] 1-to-Many (1:*) fct_ehr_events[case_id].

3. **int_event_transitions (Bridge / Fact):**
   - 48,000 pathway transitions.
   - Relationship: Configured as Many-to-Many (*:*) with bidirectional cross-filtering.
