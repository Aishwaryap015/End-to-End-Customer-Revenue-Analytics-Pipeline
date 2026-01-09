import pandas as pd
from sqlalchemy import create_engine, text

# ✅ IMPORT HERE (top of file)
from data_validation import validate_transactions

engine = create_engine(
    "postgresql://arya_stark:postgres@localhost/customer_analytics"
)

# -----------------------------
# Load raw data
# -----------------------------
transactions = pd.read_csv("data/raw/transactions.csv")
transactions["transaction_date"] = pd.to_datetime(transactions["transaction_date"])

# ✅ CALL VALIDATION HERE (BEFORE LOADING)
validate_transactions(transactions)

# -----------------------------
# Incremental logic continues
# -----------------------------
with engine.connect() as conn:
    result = conn.execute(text("""
        SELECT last_loaded_date
        FROM etl_metadata
        WHERE table_name = 'fact_transactions'
    """)).fetchone()

last_loaded_date = result[0] if result else None

if last_loaded_date:
    transactions = transactions[
        transactions["transaction_date"] > pd.to_datetime(last_loaded_date)
    ]

# -----------------------------
# Load into warehouse
# -----------------------------
if not transactions.empty:
    transactions.to_sql(
        "fact_transactions",
        engine,
        if_exists="append",
        index=False
    )

print("✅ ETL pipeline completed successfully")
