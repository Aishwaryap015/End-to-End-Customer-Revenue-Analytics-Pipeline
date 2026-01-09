SELECT
    channel,
    COUNT(DISTINCT customer_id) AS customers
FROM dim_customers
GROUP BY channel
ORDER BY customers DESC;
