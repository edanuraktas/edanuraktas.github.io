# Customer risk classification

**Status:** Draft code, not yet run on real data

## Research question
How well can logistic regression rank policies by their probability of having a claim?

## Business problem
Risk ranking supports underwriting review and portfolio monitoring.

## Dataset and data source
- [freMTPL2freq, French motor third-party liability policies (CASdatasets)](https://www.openml.org/d/41214)

## Planned data cleaning
- Create a binary target: at least one claim.
- One-hot encode categories and standardise numeric variables.
- Include log exposure as a control.

## Planned methodology
Regularised logistic regression with a stratified train and test split, evaluated on ranking, probability accuracy and calibration.

## Statistical model
`logit P(claim) = b0 + b1 x1 + ... + bk xk`

## Results
No analysis on real data has been completed yet, so no results are published.

## Visualizations
Planned:
- ROC AUC, PR AUC, Brier score, log loss
- Confusion matrix
- Calibration curve

## Limitations
- Claims are rare, so accuracy alone is misleading.
- Full-period exposure is not known when a policy is written.
- A real use would need fairness and regulatory review.

## Conclusion
To be written once results are available.

## How to run
From the repository root:

```bash
python -m pip install -r requirements.txt
python insurance-risk-analysis/04-customer-risk-classification/analysis.py
```

Outputs are written to `insurance-risk-analysis/04-customer-risk-classification/results/`.
