"""Project 04: logistic regression for the probability of at least one claim.

Data: freMTPL2freq on OpenML (data_id 41214).
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.calibration import CalibrationDisplay
from sklearn.compose import ColumnTransformer
from sklearn.datasets import fetch_openml
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (average_precision_score, brier_score_loss,
                             confusion_matrix, log_loss, precision_score,
                             recall_score, roc_auc_score)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

CATEGORICAL = ["Area", "VehGas", "VehBrand", "Region"]
NUMERIC = ["VehPower", "VehAge", "DrivAge", "BonusMalus", "LogDensity", "LogExposure"]


def prepare(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]:
    df = df[df["Exposure"].astype(float) > 0].copy()
    for col in CATEGORICAL:
        df[col] = df[col].astype(str).str.strip("'")
    df["LogDensity"] = np.log(df["Density"].astype(float))
    # Exposure strongly affects the chance of a claim, so the model controls for it.
    df["LogExposure"] = np.log(df["Exposure"].astype(float).clip(upper=1.0))
    target = (df["ClaimNb"].astype(int) > 0).astype(int)
    return df[CATEGORICAL + NUMERIC].astype({c: float for c in NUMERIC}), target


def run(df: pd.DataFrame, out: Path) -> pd.DataFrame:
    X, y = prepare(df)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, stratify=y, random_state=42)

    model = make_pipeline(
        ColumnTransformer([
            ("cat", OneHotEncoder(handle_unknown="ignore"), CATEGORICAL),
            ("num", StandardScaler(), NUMERIC)]),
        LogisticRegression(max_iter=2000))
    model.fit(X_train, y_train)
    prob = model.predict_proba(X_test)[:, 1]

    # Claims are rare: a 0.5 threshold would label nearly everyone "no claim".
    threshold = y_train.mean()
    pred = (prob >= threshold).astype(int)
    metrics = pd.DataFrame({
        "metric": ["roc_auc", "pr_auc", "brier", "log_loss", "precision", "recall", "threshold"],
        "value": [roc_auc_score(y_test, prob), average_precision_score(y_test, prob),
                  brier_score_loss(y_test, prob), log_loss(y_test, prob),
                  precision_score(y_test, pred, zero_division=0),
                  recall_score(y_test, pred), threshold]})
    metrics.to_csv(out / "metrics.csv", index=False)
    pd.DataFrame(confusion_matrix(y_test, pred), index=["actual_0", "actual_1"],
                 columns=["predicted_0", "predicted_1"]).to_csv(out / "confusion_matrix.csv")

    CalibrationDisplay.from_predictions(y_test, prob, n_bins=10, strategy="quantile")
    plt.tight_layout()
    plt.savefig(out / "calibration.png", dpi=160)
    plt.close()
    return metrics


if __name__ == "__main__":
    results = Path(__file__).resolve().parent / "results"
    results.mkdir(exist_ok=True)
    print(run(fetch_openml(data_id=41214, as_frame=True).frame, results).to_string(index=False))
