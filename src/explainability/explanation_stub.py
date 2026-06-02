def explain_alert(alert: dict) -> dict:
    return {
        "explanation_type": "feature_attribution_stub",
        "features_reviewed": list(alert.keys()),
        "note": "Replace this stub with SHAP or another approved explainability method."
    }
