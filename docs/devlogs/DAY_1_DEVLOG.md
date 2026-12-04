# Day 1 Devlog — End-to-End Churn Prediction Pipeline

- **Course Day:** Day 13 (Week 3 — ML Foundations for GenAI)
- **Notebook:** `notebooks/day1_churn_pipeline.ipynb`
- **Dataset:** Telco Customer Churn (`data/raw/telco_churn.csv`, 7,043 rows, 21 columns)
- **Pipeline:** `ColumnTransformer` (median imputation + `StandardScaler` for numeric features; most-frequent imputation + `OneHotEncoder` for categorical features) + `LogisticRegression(max_iter=1000, random_state=42)`
- **Saved Model:** `models/churn_baseline_pipeline.joblib`
- **Baseline Metrics:** Accuracy `0.8055`, Precision `0.6572`, Recall `0.5588`, ROC-AUC `0.8419`
