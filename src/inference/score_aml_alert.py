import joblib
import pandas as pd
from src.features.build_aml_features import build_aml_features

FEATURES = [
    "amount", "transaction_count_24h", "customer_risk_score", "counterparty_risk_score",
    "geo_risk_score", "peer_deviation_score", "high_velocity_flag", "large_amount_flag",
    "high_geo_risk_flag", "high_counterparty_risk_flag", "structuring_indicator"
]

def reason_codes(row: dict) -> list:
    reasons = []
    if row.get("transaction_count_24h", 0) >= 10:
        reasons.append("High transaction velocity")
    if 9000 <= row.get("amount", 0) < 10000:
        reasons.append("Potential structuring pattern")
    if row.get("counterparty_risk_score", 0) >= 0.7:
        reasons.append("High-risk counterparty")
    if row.get("geo_risk_score", 0) >= 0.7:
        reasons.append("High-risk geography exposure")
    if row.get("peer_deviation_score", 0) >= 0.7:
        reasons.append("Behavior deviates from peer group")
    return reasons

def score_aml_alert(alert: dict, model_path: str = "src/models/aml_risk_model.joblib") -> dict:
    model = joblib.load(model_path)
    df = build_aml_features(pd.DataFrame([alert]))
    risk_probability = float(model.predict_proba(df[FEATURES])[0][1])
    if risk_probability >= 0.80:
        priority = "HIGH"
    elif risk_probability >= 0.50:
        priority = "MEDIUM"
    else:
        priority = "LOW"
    return {
        "aml_risk_probability": round(risk_probability, 4),
        "alert_priority": priority,
        "reason_codes": reason_codes(alert)
    }
