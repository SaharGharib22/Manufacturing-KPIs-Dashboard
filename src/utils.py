import pandas as pd

def validate_columns(df, required_cols):
    missing = [c for c in required_cols if c not in df.columns]
    if missing:
        raise ValueError(f"Missing columns: {missing}")

def convert_numeric(df):
    for col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    return df
