# Power BI Data Refresh & Gateway Architecture
**Dashboard:** CareFlow_Dashboard.pbix  
**Host Environment:** Power BI Service & Local DirectQuery Gateway

## Refresh Strategy
- **Frequency:** Automated incremental refresh scheduled every 4 hours.
- **Historical Partitioning:** Preserves 58,102 archived clinical events.
- **Real-Time Layer:** DirectQuery ingestion for active day-of-care patient transitions.

## Data Model Cache Performance
- Data file size: ~63.1 KB compressed.
- Query render response time: < 450 ms across both KPI Summary and Conformance Matrix pages.
