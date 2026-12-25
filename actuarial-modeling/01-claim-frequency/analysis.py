"""Project 01: claim frequency with Poisson and negative binomial GLMs."""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import common  # noqa: E402


def run(df: pd.DataFrame, out: Path) -> pd.DataFrame:
    formula = "ClaimNb ~ " + common.FORMULA_TERMS
    offset = np.log(df["Exposure"])  # log exposure enters with coefficient 1

    poisson = smf.glm(formula, df, family=sm.families.Poisson(), offset=offset).fit()
    dispersion = poisson.pearson_chi2 / poisson.df_resid  # near 1 if Poisson fits

    # NB2 estimates the dispersion parameter alpha by maximum likelihood.
    negbin = smf.negativebinomial(formula, df, offset=offset).fit(
        method="bfgs", maxiter=500, disp=False)

    comparison = pd.DataFrame({
        "model": ["Poisson", "Negative binomial"],
        "log_likelihood": [poisson.llf, negbin.llf],
        "aic": [poisson.aic, negbin.aic],
        "converged": [poisson.converged, negbin.mle_retvals["converged"]],
    })
    comparison.to_csv(out / "model_comparison.csv", index=False)
    (out / "diagnostics.txt").write_text(
        f"Poisson Pearson dispersion: {dispersion:.4f}\n"
        f"Negative binomial alpha: {negbin.params['alpha']:.4f}\n", encoding="utf-8")
    (out / "poisson_summary.txt").write_text(str(poisson.summary()), encoding="utf-8")
    (out / "negbin_summary.txt").write_text(str(negbin.summary()), encoding="utf-8")

    by_age = df.assign(fitted=poisson.fittedvalues).groupby("DrivAgeBand")[
        ["ClaimNb", "fitted", "Exposure"]].sum()
    ax = (by_age[["ClaimNb", "fitted"]].div(by_age["Exposure"], axis=0)
          .rename(columns={"ClaimNb": "Observed", "fitted": "Poisson GLM"})
          .plot(kind="bar", color=["#1C2E4A", "#8AA4BF"], rot=0))
    ax.set_xlabel("Driver age band")
    ax.set_ylabel("Claims per policy-year")
    plt.tight_layout()
    plt.savefig(out / "frequency_by_age.png", dpi=160)
    plt.close()
    return comparison


if __name__ == "__main__":
    data = common.clean_frequency(common.load_frequency())
    print(run(data, common.results_dir(__file__)).to_string(index=False))
