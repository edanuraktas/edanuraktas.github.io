"""Project 02: claim severity with Gamma and lognormal models."""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from scipy import stats

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import common  # noqa: E402


def compare_distributions(amounts: np.ndarray) -> tuple[pd.DataFrame, dict]:
    """Maximum likelihood fits of two positive distributions, location fixed at 0."""
    rows, fitted = [], {}
    for name, dist in (("Gamma", stats.gamma), ("Lognormal", stats.lognorm)):
        params = dist.fit(amounts, floc=0)
        loglik = dist.logpdf(amounts, *params).sum()
        rows.append({"distribution": name, "log_likelihood": loglik,
                     "aic": 2 * 2 - 2 * loglik})
        fitted[name] = (dist, params)
    return pd.DataFrame(rows), fitted


def run(claims: pd.DataFrame, data: pd.DataFrame, out: Path) -> pd.DataFrame:
    amounts = claims.loc[claims["ClaimAmount"] > 0, "ClaimAmount"].to_numpy(float)
    pd.Series(amounts).describe(percentiles=[.5, .75, .9, .95, .99]).to_csv(
        out / "severity_summary.csv", header=["ClaimAmount"])
    comparison, fitted = compare_distributions(amounts)
    comparison.to_csv(out / "distribution_comparison.csv", index=False)

    # Gamma GLM on the average claim per policy, weighted by claim count.
    gamma = smf.glm("AvgClaim ~ " + common.FORMULA_TERMS, data,
                    family=sm.families.Gamma(sm.families.links.Log()),
                    var_weights=data["Claims"]).fit()
    (out / "gamma_glm_summary.txt").write_text(str(gamma.summary()), encoding="utf-8")

    grid = np.logspace(np.log10(amounts.min()), np.log10(amounts.max()), 300)
    bins = np.logspace(np.log10(amounts.min()), np.log10(amounts.max()), 60)
    weights = np.full(len(amounts), 1 / len(amounts))
    plt.hist(amounts, bins=bins, weights=weights, color="#C9D5E2", label="Observed")
    for name, (dist, params) in fitted.items():
        share = np.diff(dist.cdf(bins, *params))  # model probability per bin
        plt.plot(np.sqrt(bins[:-1] * bins[1:]), share, label=name)
    plt.xscale("log")
    plt.xlim(grid[0], grid[-1])
    plt.xlabel("Claim amount (EUR, log scale)")
    plt.ylabel("Share of claims")
    plt.legend()
    plt.tight_layout()
    plt.savefig(out / "severity_fit.png", dpi=160)
    plt.close()
    return comparison


if __name__ == "__main__":
    policies = common.clean_frequency(common.load_frequency())
    raw = common.load_severity()
    print(run(raw, common.clean_severity(raw, policies),
              common.results_dir(__file__)).to_string(index=False))
