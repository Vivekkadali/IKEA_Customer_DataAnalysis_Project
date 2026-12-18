# IKEA Gifting | Customer segmentation and retention

**Vivek Kadali** · Power BI · DAX · Python · SQL

Which customers should a retailer contact first when they stop buying? I compared six customer segments with a 90-day inactivity flag. **446 customers classified as Loyal had gone quiet.** They made up 14.9% of inactive customers but accounted for 31.0% of that group's historical revenue.

This independent portfolio project uses public UK retail data. IKEA Gifting is the case-study setting. The figures describe the UCI dataset and have no affiliation with IKEA.

![Average historical spend among inactive customers. Loyal £2,359, At Risk £1,932, Needs Attention £495 and Lost £429.](assets/inactive-spend.svg)

## The decision

I would test a win-back message with the **inactive Loyal** group first. Their last purchases were 91–189 days ago, compared with 190–733 days for the At Risk group. They also spent more per person. If the goal is to reach the largest pool of past spending, At Risk ranks first at £1.59 million.

Randomly split eligible inactive Loyal customers between a message and a holdout group. Compare the percentage in each group who buy again within 30 days, then check incremental gross profit after contact and discount costs. The historical data cannot establish how much a campaign will recover.

## What the report shows

The Power BI model contains **779,495 invoice lines** for **5,881 customers** from 1 December 2009 to 9 December 2011. Purchases totalled **£17.37 million**. At the final snapshot, **2,991 customers (50.9%)** had gone at least 90 days without a purchase.

| RFM segment | Customers | Revenue share | Inactive | Suggested action |
|---|---:|---:|---:|---|
| Champions | 1,291 | 68.13% | 0 | Test early access with high-value customers |
| Loyal | 1,416 | 15.55% | 446 | Separate active buyers from those eligible for a win-back test |
| At Risk | 821 | 9.13% | 821 | Test a second campaign by previous spend |
| Lost | 1,524 | 3.76% | 1,524 | Limit outreach costs and measure response |
| New | 442 | 2.26% | 0 | Offer guidance based on the most recent order |
| Needs Attention | 387 | 1.18% | 200 | Test reminders timed to the last purchase |

Revenue shares use all customers as the denominator and may differ from 100% due to rounding. The chart above uses only inactive customers.

## How I checked the numbers

1. **Power BI and DAX.** The [three-page report](assets/power-bi-home.webp) combines a landing page, a business overview and an RFM analysis. Four [DAX measures](analysis/measures.dax) count unique customers, sum sales, and calculate spend per customer and inactivity.
2. **Python.** I checked line revenue against quantity × price, grouped by customer ID and verified the inactivity flag using the last purchase date. The [export script](analysis/aggregate.py) keeps only eight [aggregate rows](data/snapshot.csv).
3. **SQL.** A [grouped query with window functions](analysis/segments.sql) compares each segment's share of inactive customers with its share of their historical purchases. The [results](data/segments.csv) show how the denominators change.

For example, inactive Loyal customers spent £1,052,133.37 out of £3,391,383.65 across all inactive customers. Dividing those values gives 31.02%. Dividing 446 by 2,991 gives 14.91%.

## Reproduce the results

From the repository root, run both commands with Python 3.10 or later. They use only the standard library and the included aggregate data.

```sh
python analysis/run.py
python analysis/chart.py
```

The first command checks the totals and rebuilds the segment table. The second redraws the chart. See [methodology and quality checks](METHODS.md) for the optional local Power BI extraction, scoring limits and data attribution.

**Source** · Daqing Chen, [Online Retail II](https://doi.org/10.24432/C5CG6D), UCI Machine Learning Repository, 2012. Derived summaries used under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
