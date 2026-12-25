# Mining accident risk analysis

**Status:** Ongoing independent data analysis

> This is a reference pipeline, not yet run on real data or matched to the 242,741 operator records. Download the two MSHA files listed at the top of `analysis.py` into a `data/` folder first.

## Analysis question
How does the frequency of injuries reported to MSHA vary across mines and years once exposure in hours worked is taken into account?

## Business problem
Occupational injury frequency matters for workers' compensation pricing, underwriting and loss prevention.

## Dataset and data source
- [U.S. Mine Safety and Health Administration (MSHA) open data](https://arlweb.msha.gov/OpenGovernmentData/OGIMSHA.asp)

## Data cleaning
- Scope: 2000 to 2025, 242,741 operator records reported to MSHA, organised as a mine-year panel.
- The repository contains a reference pipeline. It has not been run on real data, and its filters are still to be matched to the dataset used in the analysis.

## Methodology
Count regression on a mine-year panel with working hours as exposure: Poisson regression, assessment of overdispersion, and evaluation of a negative binomial model.

## Statistical model
`log E[injuries] = log(hours worked) + b0 + b1 x1 + ... + bk xk`

## Results
No analysis on real data has been completed yet, so no results are published.

## Visualizations
Planned:
- Dispersion diagnostics
- Poisson and negative binomial comparison
- Injury rate over time

## Limitations
- Injuries are reported by operators and contractors, so under-reporting is possible.
- Observational data: associations are not causal.
- Annual aggregation hides changes within a year.
- Repeated observations of the same mine are not independent.
- Contractor injuries and hours are reported separately and need consistent treatment.

## Conclusion
To be written once results are available.

## How to run
From the repository root:

```bash
python -m pip install -r requirements.txt
python insurance-risk-analysis/06-mining-accident-risk/analysis.py
```

Outputs are written to `insurance-risk-analysis/06-mining-accident-risk/results/`.
