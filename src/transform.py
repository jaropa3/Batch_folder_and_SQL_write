import pandas as pd

def data_cleaning(df):
    df.columns = (
    df.columns
    .str.strip()  
    .str.lower()   
    .str.replace(" ", "_")  
)
    return df

def validate(df):

    if df["qty"].isna().any():
        raise ValueError("qty contains null")

    if (df["unit_price"] < 0).any():
        raise ValueError("price negative")

    return df