import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import joblib
from src.features.build_aml_features import build_aml_features

DATA_PATH = "data/sample/sample_aml_transactions.csv"
MODEL_PATH = "src/models/aml_risk_model.joblib"

FEATURES = [
    "amount", "transaction_count_24h", "customer_risk_score", "counterparty_risk_score",
    "geo_risk_score", "peer_deviation_score", "high_velocity_flag", "large_amount_flag",
    "high_geo_risk_flag", "high_counterparty_risk_flag", "structuring_indicator"
]

def train():
    df = build_aml_features(pd.read_csv(DATA_PATH))
    X = df[FEATURES]
    y = df["suspicious_label"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.30, random_state=42
    )

    model = RandomForestClassifier(n_estimators=200, random_state=42, class_weight="balanced")
    model.fit(X_train, y_train)
    print(classification_report(y_test, model.predict(X_test), zero_division=0))
    joblib.dump(model, MODEL_PATH)

if __name__ == "__main__":
    train()
