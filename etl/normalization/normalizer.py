import re
import pandas as pd


def normalize_text_safe(value):
    if pd.isna(value):
        return None
    
    value = str(value).strip()
    value = re.sub(r"\s+", " ", value)
    value = re.sub(r"[^\w\s-&/]", "", value)
    return value
