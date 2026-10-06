# Healthcare Data Governance & HIPAA Compliance
**Compliance Role:** Member 4 â€” Quality & Governance Lead  
**Scope:** CareFlow Reporting & Power BI Dataset

## Privacy & De-Identification Safeguards
1. **Masked Identifiers:** Real patient MRNs were replaced with synthetic alphanumeric identifiers (case_id: P0001 to P10034).
2. **Safe Harbor PHI Stripping:** Direct patient identifiers (Names, Phone Numbers, Exact Dates of Birth) were omitted prior to BigQuery ingestion.
3. **Role-Based Row-Level Security (RLS):**
   - Hospital Administrators have aggregate enterprise visibility.
   - Attending Department Heads have access restricted to their active department nodes.
