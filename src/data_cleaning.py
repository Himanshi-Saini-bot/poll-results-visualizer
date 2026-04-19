import pandas as pd

def clean_data(df):
    df = df.dropna()
    df['Date'] = pd.to_datetime(df['Date'])
    return df