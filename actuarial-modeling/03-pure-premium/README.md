# Insurance pure premium modeling

**Status:** Draft code, not yet run on real data

## Research question
How well does a frequency-severity pure premium separate lower and higher loss policies on held-out data?

## Business problem
The pure premium is the expected claim cost before expenses and margin, the starting point of a tariff.

## Dataset and data source
- [freMTPL2freq, French motor third-party liability policies (CASdatasets)](https://www.openml.org/d/41214)
- [freMTPL2sev, claim amounts for the same portfolio](https://www.openml.org/d/41215)

## Planned data cleaning
- Same rules as projects 01 and 02.
- Random 75/25 split of policies for training and testing.

## Planned methodology
A Poisson frequency GLM and a Gamma severity GLM are fitted on training data and multiplied on the test data. Results are checked by decile and by actual-to-expected ratio.

## Statistical model
`Pure premium = E[frequency] x E[severity]`

## Results
No analysis on real data has been completed yet, so no results are published.

## Visualizations
Planned:
- Lift chart by premium decile
- Holdout actual-to-expected ratio

## Limitations
- Assumes frequency and severity are independent given the rating factors.
- Excludes expenses, profit margin and reinsurance cost.
- Large claims can dominate the holdout comparison.

## Conclusion
To be written once results are available.

## How to run
From the repository root:

```bash
python -m pip install -r requirements.txt
python actuarial-modeling/03-pure-premium/analysis.py
```

Outputs are written to `actuarial-modeling/03-pure-premium/results/`.
