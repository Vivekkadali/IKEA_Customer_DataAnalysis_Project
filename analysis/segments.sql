-- One row per RFM segment. The input stores GBP in integer pence.
WITH segments AS (
  SELECT segment,
         SUM(customers) AS buyers,
         SUM(revenue_pence) AS sales,
         SUM(CASE WHEN inactive = 1 THEN customers ELSE 0 END) AS quiet,
         SUM(CASE WHEN inactive = 1 THEN revenue_pence ELSE 0 END) AS quiet_sales
  FROM snapshot
  GROUP BY segment
)
SELECT segment, buyers,
       ROUND(sales / 100.0, 2) AS revenue_gbp,
       ROUND(100.0 * sales / SUM(sales) OVER (), 2) AS revenue_share_pct,
       quiet AS inactive_buyers,
       ROUND(100.0 * quiet / NULLIF(buyers, 0), 2) AS inactive_pct,
       ROUND(quiet_sales / 100.0, 2) AS inactive_revenue_gbp,
       ROUND(100.0 * quiet / NULLIF(SUM(quiet) OVER (), 0), 2) AS inactive_buyer_share_pct,
       ROUND(100.0 * quiet_sales / NULLIF(SUM(quiet_sales) OVER (), 0), 2) AS inactive_revenue_share_pct,
       ROUND(quiet_sales / NULLIF(100.0 * quiet, 0), 2) AS avg_per_inactive_buyer_gbp
FROM segments
ORDER BY sales DESC;
