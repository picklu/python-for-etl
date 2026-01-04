import pandas as pd


def profile_series(series: pd.Series) -> dict:
    """
    Profile a data series of a dataframe
    
    :param series: Any column of a dataframe
    :type series: pd.Series
    :return: dictionary of profile metrics
    """
    return {
         "row_count": len(series),
         "unique_count": series.nunique(dropna=True),
         "null_pct": series.isna().mean(),
         "top_values": series.value_counts(dropna=True).head(10).to_dict()
    }

def infer_column_type(series: pd.Series) -> str:
    unique_ratio = series.nunique(dropna=True) / max(len(series), 1)
    
    if unique_ratio < 0.05:
        return "categorical"
    elif unique_ratio < 0.5:
        return "semi_categorical"
    else:
        return "free_text"
