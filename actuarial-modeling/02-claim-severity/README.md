# Insurance claim severity modeling

**Status:** Draft code, not yet run on real data

## Research question
Does a Gamma or a lognormal distribution better describe positive claim amounts, and how does average severity vary across risk groups?

## Business problem
Severity drives loss cost and capital needs. The upper tail matters for large-loss loading and reinsurance.

## Dataset and data source
- [freMTPL2sev, claim amounts for the same portfolio](https://www.openml.org/d/41215)
- [freMTPL2freq, French motor third-party liability policies (CASdatasets)](https://www.openml.org/d/41214)

## Planned data cleaning
- Keep positive claim amounts.
- Average amounts per policy and keep the claim count as a weight.
- Join claims to policy characteristics by policy ID.

## Planned methodology
Maximum likelihood fits of Gamma and lognormal distributions compared by AIC, then a Gamma GLM with a log link weighted by claim count.

## Statistical model
`Y ~ Gamma, log E[Y] = b0 + b1 x1 + ... + bk xk`

## Results
No analysis on real data has been completed yet, so no results are published.

## Visualizations
Planned:
- Severity summary and percentiles
- Distribution comparison
- Gamma GLM coefficients
- Observed and fitted severity chart

## Limitations
- Two-parameter distributions may fit large claims poorly.
- No separate large-loss model yet.
- No claims development or inflation adjustment.

## Conclusion
To be written once results are available.

## How to run
From the repository root:

```bash
python -m pip install -r requirements.txt
python actuarial-modeling/02-claim-severity/analysis.py
```

Outputs are written to `actuarial-modeling/02-claim-severity/results/`.
