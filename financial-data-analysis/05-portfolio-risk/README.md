# Financial portfolio risk analysis

**Status:** Draft code, not yet run on real data

## Research question
How much can an equal-weighted US industry portfolio lose in a day, and do historical VaR estimates hold up in a backtest?

## Business problem
Banks and insurers need measured, testable estimates of market risk.

## Dataset and data source
- [Kenneth R. French Data Library, 5 Industry Portfolios (daily)](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html)

## Planned data cleaning
- Read the value-weighted daily table and convert percent to decimals.
- Remove missing-value codes.
- Restrict the sample to 2000 onward.

## Planned methodology
Annualised return and volatility, maximum drawdown, historical and normal VaR, expected shortfall, and a rolling 250-day backtest with the Kupiec test.

## Statistical model
`VaR(99%) = negative of the 1% quantile of daily returns`

## Results
No analysis on real data has been completed yet, so no results are published.

## Visualizations
Planned:
- Risk summary table
- Cumulative performance and rolling volatility
- VaR backtest

## Limitations
- Industry portfolios are research series, not investable funds.
- Ignores transaction costs and taxes.
- Historical patterns may not repeat.
- The normal VaR understates fat tails when they are present.

## Conclusion
To be written once results are available.

## How to run
From the repository root:

```bash
python -m pip install -r requirements.txt
python financial-data-analysis/05-portfolio-risk/analysis.py
```

Outputs are written to `financial-data-analysis/05-portfolio-risk/results/`.
