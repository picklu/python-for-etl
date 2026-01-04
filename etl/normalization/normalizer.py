import re
import pandas as pd


def normalize_text_safe(value):
    if pd.isna(value):
        return None
    
    value = str(value).strip()
    value = re.sub(r"\s+", " ", value)
    value = re.sub(r"[^\w\s-&/]", "", value)
    return value

def normalize_series(series: pd.Series) -> pd.Series:
    cleaned = series.apply(normalize_text_safe)

    avg_len = cleaned.dropna().str.len().mean()
    if avg_len and avg_len <= 15:
        return cleaned.str.upper()
    else:
        return cleaned.str.title()
