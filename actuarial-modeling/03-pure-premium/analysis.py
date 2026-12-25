"""Project 03: pure premium = expected frequency x expected severity."""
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


def run(policies: pd.DataFrame, claims: pd.DataFrame, out: Path,
        seed: int = 42) -> pd.DataFrame:
    # Hold out 25% of policies to check the premium on unseen data.
    test_mask = np.random.default_rng(seed).random(len(policies)) < 0.25
    train, test = policies[~test_mask], policies[test_mask].copy()

    frequency = smf.glm("ClaimNb ~ " + common.FORMULA_TERMS, train,
                        family=sm.families.Poisson(),
                        offset=np.log(train["Exposure"])).fit()
    train_claims = common.clean_severity(claims, train)
    severity = smf.glm("AvgClaim ~ " + common.FORMULA_TERMS, train_claims,
                       family=sm.families.Gamma(sm.families.links.Log()),
                       var_weights=train_claims["Claims"]).fit()

    test["exp_frequency"] = frequency.predict(test, offset=np.zeros(len(test)))
    test["exp_severity"] = severity.predict(test)
    test["pure_premium"] = test["exp_frequency"] * test["exp_severity"]  # annual
    test["expected_loss"] = test["pure_premium"] * test["Exposure"]

    paid = claims.assign(IDpol=claims["IDpol"].astype("int64")).groupby("IDpol")["ClaimAmount"].sum()
    test["actual_loss"] = test["IDpol"].map(paid).fillna(0.0)

    test["decile"] = pd.qcut(test["pure_premium"].rank(method="first"), 10,
                             labels=range(1, 11))
    lift = test.groupby("decile", observed=True)[
        ["expected_loss", "actual_loss", "Exposure"]].sum()
    lift.to_csv(out / "lift_by_decile.csv")
    ratio = test["actual_loss"].sum() / test["expected_loss"].sum()
    (out / "diagnostics.txt").write_text(
        f"Holdout actual / expected loss: {ratio:.4f}\n", encoding="utf-8")

    (lift[["expected_loss", "actual_loss"]].div(lift["Exposure"], axis=0)
     .plot(marker="o", color=["#8AA4BF", "#1C2E4A"]))
    plt.xlabel("Predicted pure premium decile")
    plt.ylabel("Loss per policy-year (EUR)")
    plt.tight_layout()
    plt.savefig(out / "lift_chart.png", dpi=160)
    plt.close()
    return lift


if __name__ == "__main__":
    data = common.clean_frequency(common.load_frequency())
    print(run(data, common.load_severity(), common.results_dir(__file__)).round(0))
