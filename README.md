# RetailMind AI

RetailMind AI is an end-to-end retail AI platform built incrementally—one module per day—combining ML pipelines, model evaluation, and serving into a unified product.

## Project Structure

- `data/raw/` — Raw datasets (Telco Customer Churn CSV)
- `data/processed/` — Processed datasets
- `notebooks/` — Daily incremental notebooks
- `models/` — Persisted `.joblib` pipelines
- `src/` — Shared source modules
- `tests/` — Automated tests
- `docs/devlogs/` — Daily development logs
- `docs/` — Documentation and index

## Baseline Metrics (Day 1 — Logistic Regression)

| Metric | Score |
| :--- | :---: |
| Accuracy | 0.8055 |
| Precision | 0.6572 |
| Recall | 0.5588 |
| ROC-AUC | 0.8419 |
