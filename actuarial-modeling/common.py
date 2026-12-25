"""Shared data loading for the French motor third-party liability projects.

Source: freMTPL2freq and freMTPL2sev (CASdatasets), hosted on OpenML
(data_id 41214 and 41215). Downloaded on first run and cached by scikit-learn.
"""
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.datasets import fetch_openml

# Rating factors used in the GLMs.
FORMULA_TERMS = (
    "C(Area) + C(VehGas) + VehPower + VehAge + "
    "C(DrivAgeBand) + np.log(BonusMalus) + np.log(Density)"
)


def load_frequency() -> pd.DataFrame:
    return fetch_openml(data_id=41214, as_frame=True).frame


def load_severity() -> pd.DataFrame:
    return fetch_openml(data_id=41215, as_frame=True).frame


def clean_frequency(df: pd.DataFrame) -> pd.DataFrame:
    """Apply the documented cleaning rules to the policy table."""
    df = df.copy()
    df["IDpol"] = df["IDpol"].astype("int64")
    df["ClaimNb"] = df["ClaimNb"].astype(int).clip(upper=4)  # modeling choice
    df["Exposure"] = df["Exposure"].astype(float).clip(upper=1.0)  # policy-years
    for col in ("Area", "VehGas"):
        df[col] = df[col].astype(str).str.strip("'")
    for col in ("VehPower", "VehAge", "DrivAge", "BonusMalus", "Density"):
        df[col] = df[col].astype(float)
    df["DrivAgeBand"] = pd.cut(
        df["DrivAge"], [17, 25, 35, 50, 65, np.inf],
        labels=["18-25", "26-35", "36-50", "51-65", "66+"],
    ).astype(str)
    return df[df["Exposure"] > 0].reset_index(drop=True)


def clean_severity(sev: pd.DataFrame, policies: pd.DataFrame) -> pd.DataFrame:
    """One row per claiming policy: average claim, claim count and rating factors."""
    sev = sev[sev["ClaimAmount"] > 0].copy()
    sev["IDpol"] = sev["IDpol"].astype("int64")
    grouped = sev.groupby("IDpol")["ClaimAmount"].agg(AvgClaim="mean", Claims="size")
    return grouped.reset_index().merge(policies, on="IDpol", how="inner")


def results_dir(script_file: str) -> Path:
    out = Path(script_file).resolve().parent / "results"
    out.mkdir(exist_ok=True)
    return out
