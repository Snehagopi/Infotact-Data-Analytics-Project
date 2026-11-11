# PM4Py Process Mining Discovery & Event Log Formatting
**Framework:** PM4Py v2.7.8 (Python Process Mining Library)  
**Input:** 58,102 Clean EHR Events

## Discovery Configuration
`python
import pm4py
from pm4py.objects.log.util import dataframe_utils
from pm4py.objects.conversion.log import converter as log_converter

df = dataframe_utils.convert_timestamp_columns_in_df(df)
parameters = {
    log_converter.Variants.TO_EVENT_LOG.value.Parameters.CASE_ID_KEY: 'case_id',
    log_converter.Variants.TO_EVENT_LOG.value.Parameters.ACTIVITY_KEY: 'activity_name',
    log_converter.Variants.TO_EVENT_LOG.value.Parameters.TIMESTAMP_KEY: 'timestamp'
}
event_log = log_converter.apply(df, parameters=parameters)
net, initial_marking, final_marking = pm4py.discover_petri_net_inductive(event_log)
`
## Process Insights
- Total Process Transitions Discovered: 48,000.
- Peak Bottleneck Node: Triage -> Doctor Assessment.

## Detailed Quality Audit & Metric Verification (2026-10-13 15:20:00)
- **Lead Evaluator:** Sneha Gopi (snehagopi18@gmail.com)
- **Role:** Member 4 â€” BI & Quality Lead / BI Dashboard Developer
- **Topic Evaluated:** PM4Py Alpha Miner Discovery
- **Patient Universe:** 10,034 distinct patients validated in dimensional model DimPatient.
- **Event Volume:** 58,102 clinical transactions reconciled across hospital care units.
- **Pathway Transitions:** 48,000 recorded patient handoffs evaluated in int_event_transitions.
- **Operational Metrics:** ALOS confirmed at 0.06 days (~1.44 hours) and overall average clinical wait at 19.26 minutes.
- **Bottleneck Review:** Triage to Doctor Assessment confirmed as the peak waiting bottleneck at 27.46 minutes.
- **Quality Conformance:** Overall clinical process conformance rate verified at 99.0%, surpassing the 85.0% institutional SLA benchmark.
- **Rework Detection:** 130 cases identified with repeated clinical diagnostic tests or repeat imaging loops.
