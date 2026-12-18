# Methodology and quality checks

## What one row means

The public [snapshot](data/snapshot.csv) groups customers by their stored RFM segment and inactivity flag. Each customer belongs to one group. Four segments have only one activity state, so the six segments produce eight rows. A missing combination means zero customers.

| Field | Definition |
|---|---|
| segment | Customer classification stored in the report |
| inactive | 1 when at least 90 days have passed since the last purchase, otherwise 0 |
| customers | Distinct customer IDs in the group |
| revenue_pence | Historical purchase value in integer pence for this group |
| min_days, max_days | Shortest and longest time since last purchase, in days |

The [output table](data/segments.csv) uses pounds. The share of inactive revenue divides a segment's historical purchases by all purchases from inactive customers. Average spend is blank when a segment has no inactive customers.

## Why the segment label and the inactivity flag differ

RFM combines **recency** (time since last purchase), **frequency** (purchase count) and **monetary value** (total spend). A strong purchase history can keep a customer in Loyal even after 90 days of inactivity. The analysis uses the report's existing segment assignments. The original scoring code was unavailable, so this project does not reconstruct the rules for assigning scores.

## Checks on the source model

| Check | Result and interpretation |
|---|---|
| Unit of analysis | 779,495 lines aggregated to 5,881 customers. Each ID has one segment and one inactivity flag. |
| Revenue | All line amounts agree with quantity × price to the penny. Customer totals match stored monetary values. Summing those stored values across repeated lines would overcount revenue. |
| Recency | All customer recencies agree with the time since the last purchase on 9 December 2011. The 90-day rule reproduces all 2,991 inactive flags. No customer is exactly at 90 days in this snapshot. |
| Frequency | For 5,880 of 5,881 customers, the stored frequency equals the distinct invoice count. One has 17 recorded purchases and 16 distinct invoices. The segment is retained pending a check of the upstream invoice identifiers. |
| Scope | The source dataset has 1,067,371 rows. The report contains positive quantities only. Its totals represent historical purchases. The original cleaning steps and treatment of cancellations cannot be reconstructed from the report alone. |
| Currency | UCI specifies sterling. The portfolio reports the underlying values in GBP, with no exchange-rate conversion. |
| Time | The inactivity flag describes the final snapshot. Filtering earlier invoices with that same flag would mix historical activity with later outcomes. A historical churn trend would require recomputing recency at each cutoff. |

The retailer serves wholesale and individual buyers. Large orders may influence averages. Historical spending is one way to prioritise a test, and the response rate must be measured separately.

## Optional local extraction

The included snapshot is sufficient to reproduce the published analysis. A report owner with the original PBIX can rebuild that snapshot locally with Python 3.12 and the following commands.

```sh
python -m pip install pbixray==0.15.6 pandas==3.1.2
python analysis/aggregate.py "/path/to/report.pbix"
python analysis/run.py
python analysis/chart.py
```

The extraction reads the embedded Sheet1 table, verifies totals and exports group summaries. The public repository excludes the internal brief, original model, machine-specific source paths and individual records.

## Source and adaptation

Chen, D. (2012). [Online Retail II](https://archive.ics.uci.edu/dataset/502/online+retail+ii). UCI Machine Learning Repository. [DOI 10.24432/C5CG6D](https://doi.org/10.24432/C5CG6D) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

The project groups purchase lines from the report by customer, then aggregates by RFM segment and inactivity. The stored classifications and derived statistics are specific to this case study. The data provider has not endorsed this analysis.
