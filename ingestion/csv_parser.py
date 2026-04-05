import pandas as pd

def parse_csv(file_path):
    df = pd.read_csv(file_path)
    rows = []
    for _, row in df.iterrows():
        rows.append(" | ".join([f"{k}: {v}" for k, v in row.items()]))
    return rows
