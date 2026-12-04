import joblib
import pandas as pd


def test_saved_churn_pipeline_predicts() -> None:
    pipeline = joblib.load("models/churn_baseline_pipeline.joblib")
    sample_row = pd.read_csv("data/raw/telco_churn.csv").drop(columns=["customerID", "Churn"]).iloc[[0]].copy()
    sample_row["TotalCharges"] = pd.to_numeric(sample_row["TotalCharges"], errors="coerce")
    prediction = pipeline.predict(sample_row)
    probability = pipeline.predict_proba(sample_row)
    assert prediction[0] in (0, 1)
    assert 0.0 <= probability[0, 1] <= 1.0
