import pandas as pd


def detect_rare_values(series: pd.Series, min_freq: int = 10) -> pd.Series:
    counts = series.value_counts()
    rare = counts[counts < min_freq].index
    return series.isin(rare)

def build_anomaly_log(df, column):
    return df.loc[df[f"{column}_anomaly"], [column]]