import os
import pandas as pd

def save_raw(data):
    os.makedirs("data/raw",exist_ok=True)
    df = pd.DataFrame(data)
    df.to_csv("data/raw/users_raw.csv",index=False)

def save_clean(records):
    os.makedirs("data/processed",exist_ok=True)
    df = pd.DataFrame(records)
    df.to_csv("data/processed/users_clean.csv",index=False)