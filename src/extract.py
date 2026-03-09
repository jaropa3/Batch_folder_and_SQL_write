import pandas as pd
from pathlib import Path

def read_input(path):
        
    if not path.exists():
        raise FileNotFoundError(f"Directory not found: {path}")
    
    return sorted(path.glob("*.csv"))

def read_folder(path):
    dfs = []

    for file in read_input(path):
        for chunk in pd.read_csv(file, chunksize=100_000):
            dfs.append(chunk)

    df_all = pd.concat(dfs, ignore_index=True)
    return df_all