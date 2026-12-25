# Insurance claim frequency modeling

**Status:** Draft code, not yet run on real data

## Research question
Which policy and driver characteristics are associated with motor claim frequency, and is the Poisson assumption adequate?

## Business problem
Expected claim frequency is one of the two building blocks of an insurance premium. A poor frequency model misprices risk groups and invites adverse selection.

## Dataset and data source
- [freMTPL2freq, French motor third-party liability policies (CASdatasets)](https://www.openml.org/d/41214)

## Planned data cleaning
- Cap claim count at 4 and exposure at one policy-year (documented modeling choices).
- Standardise category labels.
- Group driver age into bands.

## Planned methodology
Generalized linear models with a log link and log exposure as an offset. A dispersion check follows the Poisson fit, then a negative binomial model is compared on log-likelihood and AIC.

## Statistical model
`log E[N] = log(exposure) + b0 + b1 x1 + ... + bk xk, with N Poisson or negative binomial`

## Results
No analysis on real data has been completed yet, so no results are published.

## Visualizations
Planned:
- Model comparison table
- Pearson dispersion statistic
- Observed and fitted frequency by driver age

## Limitations
- One French motor portfolio; findings do not transfer directly to other markets.
- Associations are not causal effects.
- No interaction terms in the first version.
- Performance is assessed in-sample in the first version.

## Conclusion
To be written once results are available.

## How to run
From the repository root:

```bash
python -m pip install -r requirements.txt
python actuarial-modeling/01-claim-frequency/analysis.py
```

Outputs are written to `actuarial-modeling/01-claim-frequency/results/`.
