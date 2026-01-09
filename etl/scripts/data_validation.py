import pandas as pd

def validate_transactions(df):
    errors = []

    if df["transaction_id"].isnull().any():
        errors.append("Null transaction_id found")

    if (df["revenue"] < 0).any():
        errors.append("Negative revenue detected")

    if df["transaction_id"].duplicated().any():
        errors.append("Duplicate transaction_id found")

    if errors:
        raise ValueError(" | ".join(errors))

    print("✅ Data validation passed")
