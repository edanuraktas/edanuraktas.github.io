"""Project 05: return, volatility and Value at Risk of an industry portfolio.

Data: Kenneth R. French Data Library, 5 Industry Portfolios (daily).
"""
import io
import urllib.request
import zipfile
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

URL = ("https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/"
       "5_Industry_Portfolios_daily_CSV.zip")


def parse(text: str) -> pd.DataFrame:
    """Read the first table in the file (value-weighted daily returns, in percent)."""
    header, rows = None, []
    for line in text.splitlines():
        cells = [c.strip() for c in line.split(",")]
        if header is None:
            if len(cells) == 6 and cells[0] == "":
                header = cells[1:]
        elif len(cells[0]) == 8 and cells[0].isdigit():
            rows.append(cells)
        elif rows:
            break
    df = pd.DataFrame(rows, columns=["date"] + header)
    df["date"] = pd.to_datetime(df["date"], format="%Y%m%d")
    returns = df.set_index("date").astype(float)
    return returns.mask(returns <= -99).dropna() / 100  # -99.99 marks missing


def load() -> pd.DataFrame:
    with urllib.request.urlopen(URL, timeout=60) as response:
        archive = zipfile.ZipFile(io.BytesIO(response.read()))
    return parse(archive.read(archive.namelist()[0]).decode("latin-1"))


def kupiec_p_value(breaches: int, days: int, level: float) -> float:
    """Proportion-of-failures test: does the breach rate match 1 - level?"""
    p, q = 1 - level, breaches / days

    def loglik(prob):
        a = breaches * np.log(prob) if breaches else 0.0
        b = (days - breaches) * np.log(1 - prob) if days > breaches else 0.0
        return a + b

    return float(stats.chi2.sf(-2 * (loglik(p) - loglik(q)), df=1))


def run(returns: pd.DataFrame, out: Path, level: float = 0.99) -> pd.Series:
    port = returns.mean(axis=1)  # equal weights, rebalanced daily
    wealth = (1 + port).cumprod()
    var_hist = -port.quantile(1 - level)
    var_normal = -(port.mean() + port.std() * stats.norm.ppf(1 - level))

    # Backtest: each day's VaR uses only the previous 250 trading days.
    rolling_var = -port.rolling(250).quantile(1 - level).shift(1)
    valid = rolling_var.notna()
    breaches = int((port[valid] < -rolling_var[valid]).sum())

    summary = pd.Series({
        "annualised_return": wealth.iloc[-1] ** (252 / len(port)) - 1,
        "annualised_volatility": port.std() * np.sqrt(252),
        "max_drawdown": (wealth / wealth.cummax() - 1).min(),
        "historical_var_1d": var_hist,
        "normal_var_1d": var_normal,
        "expected_shortfall_1d": -port[port <= -var_hist].mean(),
        "backtest_days": int(valid.sum()),
        "backtest_breaches": breaches,
        "kupiec_p_value": kupiec_p_value(breaches, int(valid.sum()), level),
    })
    summary.to_csv(out / "risk_summary.csv", header=["value"])

    fig, axes = plt.subplots(2, 1, figsize=(8, 6), sharex=True)
    axes[0].plot(wealth, color="#1C2E4A")
    axes[0].set_ylabel("Growth of 1 unit")
    axes[1].plot(port.rolling(60).std() * np.sqrt(252), color="#2F5578")
    axes[1].set_ylabel("60-day volatility")
    plt.tight_layout()
    plt.savefig(out / "performance.png", dpi=160)
    plt.close()
    return summary


if __name__ == "__main__":
    results = Path(__file__).resolve().parent / "results"
    results.mkdir(exist_ok=True)
    print(run(load().loc["2000-01-01":], results))
