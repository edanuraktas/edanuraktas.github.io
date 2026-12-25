"""Project 06: mine accident frequency with exposure-adjusted count models.

Reference pipeline for MSHA open data. It is NOT yet matched to the
242,741 operator records reported to MSHA used in the analysis: compare the printed count and filters before using output.

Download and unzip into the data/ folder next to this file:
  https://arlweb.msha.gov/OpenGovernmentData/DataSets/Accidents.zip
  https://arlweb.msha.gov/OpenGovernmentData/DataSets/MinesProdYearly.zip
"""
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf

YEARS = (2000, 2025)
# DEGREE_INJURY_CD 01-06: fatality through "no days away, no restrictions".
INJURY_CODES = {"01", "02", "03", "04", "05", "06"}
ANALYSIS_RECORDS = 242_741


def read_msha(path: Path, columns: list[str]) -> pd.DataFrame:
    return pd.read_csv(path, sep="|", usecols=columns, dtype=str, encoding="latin-1")


def build_panel(accidents: pd.DataFrame, production: pd.DataFrame) -> tuple[pd.DataFrame, int]:
    """One row per mine and year, with injury count and operator hours worked."""
    acc = accidents.copy()
    acc["CAL_YR"] = pd.to_numeric(acc["CAL_YR"], errors="coerce")
    acc = acc[acc["CAL_YR"].between(*YEARS)
              & acc["DEGREE_INJURY_CD"].str.zfill(2).isin(INJURY_CODES)
              # Contractor hours are reported separately, so drop contractor injuries.
              & acc["CONTRACTOR_ID"].isna()]

    prod = production.copy()
    prod["CAL_YR"] = pd.to_numeric(prod["CAL_YR"], errors="coerce")
    prod["ANNUAL_HOURS"] = pd.to_numeric(prod["ANNUAL_HOURS"], errors="coerce")
    prod = prod[prod["CAL_YR"].between(*YEARS) & (prod["ANNUAL_HOURS"] > 0)]

    panel = (prod.groupby(["MINE_ID", "CAL_YR"], as_index=False)
             .agg(hours=("ANNUAL_HOURS", "sum"), coal_metal=("COAL_METAL_IND", "first")))
    counts = acc.groupby(["MINE_ID", "CAL_YR"]).size().rename("injuries").reset_index()
    panel = panel.merge(counts, on=["MINE_ID", "CAL_YR"], how="left")
    panel["injuries"] = panel["injuries"].fillna(0).astype(int)
    panel["coal_metal"] = panel["coal_metal"].fillna("unknown")
    return panel, int(panel["injuries"].sum())


def fit_models(panel: pd.DataFrame, out: Path) -> pd.DataFrame:
    formula = "injuries ~ C(coal_metal) + C(CAL_YR)"
    offset = np.log(panel["hours"])
    groups = pd.factorize(panel["MINE_ID"])[0]  # repeated years per mine
    robust = {"cov_type": "cluster", "cov_kwds": {"groups": groups}}

    poisson = smf.glm(formula, panel, family=sm.families.Poisson(),
                      offset=offset).fit(**robust)
    dispersion = poisson.pearson_chi2 / poisson.df_resid
    # Start values from Poisson help the optimiser converge.
    start = np.append(poisson.params.to_numpy(), 1.0)
    negbin = smf.negativebinomial(formula, panel, offset=offset).fit(
        start_params=start, method="bfgs", maxiter=1000, disp=False, **robust)

    table = pd.DataFrame({
        "model": ["Poisson", "Negative binomial"],
        "log_likelihood": [poisson.llf, negbin.llf],
        "aic": [poisson.aic, negbin.aic],
        "converged": [poisson.converged, negbin.mle_retvals["converged"]]})
    table.to_csv(out / "model_comparison.csv", index=False)
    (out / "diagnostics.txt").write_text(
        f"Poisson Pearson dispersion: {dispersion:.4f}\n"
        f"Negative binomial alpha: {negbin.params['alpha']:.4f}\n", encoding="utf-8")
    (out / "poisson_summary.txt").write_text(str(poisson.summary()), encoding="utf-8")
    (out / "negbin_summary.txt").write_text(str(negbin.summary()), encoding="utf-8")
    return table


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    results = here / "results"
    results.mkdir(exist_ok=True)
    accidents = read_msha(here / "data" / "Accidents.txt",
                          ["MINE_ID", "CAL_YR", "DEGREE_INJURY_CD", "CONTRACTOR_ID"])
    production = read_msha(here / "data" / "MinesProdYearly.txt",
                           ["MINE_ID", "CAL_YR", "ANNUAL_HOURS", "COAL_METAL_IND"])
    panel, total = build_panel(accidents, production)
    print(f"Mine-years: {len(panel):,} | injuries in panel: {total:,} "
          f"| analysis figure: {ANALYSIS_RECORDS:,}")
    print(fit_models(panel, results).to_string(index=False))
