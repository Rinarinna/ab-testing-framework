# A/B testing framework

**New demonstration implementation · synthetic data.** Created for this repository. All figures come from the included example run. They describe no prior personal or organizational work.

## Study design

When does an apparent conversion increase warrant an allocation check?

Three synthetic count tables model independent users with one binary outcome each. Call compare(control_successes, control_total, treatment_successes, treatment_total). Use a prespecified 50/50 split, fixed horizon, two-sided pooled z test at 5% and Pearson sample-ratio mismatch (SRM) test at 1%. A flagged allocation suppresses the decision. Reject means reject equal rates. The three examples are separate scenarios.

The 95% percentile interval uses 10,000 independent within-arm binomial draws, equivalent to resampling binary observations (seed 42). planned_mde is the approximate absolute minimum detectable effect at 80% power, baseline 10%, 5,000 users per arm. Rates and intervals are fractions.

The balanced increase is 1.6 percentage points. The larger two-point increase has a severe allocation mismatch. Investigate assignment before interpreting it. Large-sample tests can fail for sparse counts. Repeated looks, clusters and multiple comparisons require different designs.

## Reproduce locally

Use Python 3.13 from the repository root. The following commands target macOS and Linux. On Windows activate with `.venv\Scripts\activate`.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m study
python -m unittest discover -s tests -v
```

The analysis runs offline after installation. GitHub Actions repeats the run and compares report files within the same environment. Floating-point details can vary across platforms.

## Recorded run

| case | delta | ci_low | ci_high | p_value | decision |
|---|---|---|---|---|---|
| Equal rates | 0.0 | -0.0116 | 0.0116 | 1.0 | inconclusive |
| Higher rate | 0.016 | 0.0038 | 0.0282 | 0.009952 | reject |
| Imbalance | 0.02 | 0.007636 | 0.032424 | 0.001409 | check allocation |



![Synthetic experiments | Treatment minus control](reports/comparison.svg)

[Full CSV](reports/summary.csv) · [JSON](reports/metrics.json) · [Analysis notebook](notebooks/analysis.ipynb) · [Implementation](study/study.py)

The notebook uses the same environment in an optional Jupyter frontend. Run all cells in order. The CLI regenerates all three report files. README values are a snapshot.
