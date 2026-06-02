import pandas as pd

def build_aml_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["high_velocity_flag"] = (df["transaction_count_24h"] >= 10).astype(int)
    df["large_amount_flag"] = (df["amount"] >= 10000).astype(int)
    df["high_geo_risk_flag"] = (df["geo_risk_score"] >= 0.7).astype(int)
    df["high_counterparty_risk_flag"] = (df["counterparty_risk_score"] >= 0.7).astype(int)
    df["structuring_indicator"] = ((df["amount"] >= 9000) & (df["amount"] < 10000)).astype(int)
    return df
