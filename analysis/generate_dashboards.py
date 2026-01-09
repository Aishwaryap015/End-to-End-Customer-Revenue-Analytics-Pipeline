# =============================
# Imports
# =============================
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from sqlalchemy import create_engine

# =============================
# Setup
# =============================
os.makedirs("dashboards/screenshots", exist_ok=True)

engine = create_engine(
    "postgresql://arya_stark:postgres@localhost/customer_analytics"
)

# =============================
# 1. Revenue Trend Dashboard
# =============================
revenue_query = """
SELECT
    DATE_TRUNC('month', transaction_date) AS month,
    SUM(revenue) AS total_revenue
FROM fact_transactions
GROUP BY 1
ORDER BY 1;
"""

df_revenue = pd.read_sql(revenue_query, engine)

plt.figure(figsize=(8, 5))
plt.plot(df_revenue["month"], df_revenue["total_revenue"], marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.grid(True)
plt.tight_layout()
plt.savefig("dashboards/screenshots/revenue_trend.png")
plt.close()

# =============================
# 2. Channel Performance Dashboard
# =============================
channel_query = """
SELECT
    channel,
    COUNT(DISTINCT customer_id) AS customers
FROM dim_customers
GROUP BY channel
ORDER BY customers DESC;
"""

df_channel = pd.read_sql(channel_query, engine)

plt.figure(figsize=(7, 5))
plt.bar(df_channel["channel"], df_channel["customers"])
plt.title("Customer Acquisition by Channel")
plt.xlabel("Channel")
plt.ylabel("Customers")
plt.tight_layout()
plt.savefig("dashboards/screenshots/channel_performance.png")
plt.close()

# =============================
# 3. Cohort Heatmap Dashboard
# =============================
cohort_query = """
SELECT
    DATE_TRUNC('month', c.signup_date) AS cohort_month,
    DATE_TRUNC('month', f.transaction_date) AS activity_month,
    SUM(f.revenue) AS revenue
FROM dim_customers c
JOIN fact_transactions f
    ON c.customer_id = f.customer_id
GROUP BY 1, 2
ORDER BY 1, 2;
"""

df_cohort = pd.read_sql(cohort_query, engine)

df_cohort["cohort_month"] = df_cohort["cohort_month"].dt.to_period("M")
df_cohort["activity_month"] = df_cohort["activity_month"].dt.to_period("M")

cohort_pivot = df_cohort.pivot_table(
    index="cohort_month",
    columns="activity_month",
    values="revenue",
    aggfunc="sum"
).fillna(0)

plt.figure(figsize=(10, 6))
sns.heatmap(cohort_pivot, annot=True, fmt=".0f", cmap="Blues")
plt.title("Customer Cohort Revenue Analysis")
plt.xlabel("Activity Month")
plt.ylabel("Cohort Month")
plt.tight_layout()
plt.savefig("dashboards/screenshots/cohort_analysis.png")
plt.close()

print("✅ Dashboard images generated successfully")
