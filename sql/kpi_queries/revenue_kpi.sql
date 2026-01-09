SELECT
    DATE_TRUNC('month', transaction_date) AS month,
    SUM(revenue) AS total_revenue
FROM fact_transactions
GROUP BY 1
ORDER BY 1;
