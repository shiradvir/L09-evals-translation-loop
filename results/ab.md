# A/B Paired Permutation Test (`results/A.csv` vs `results/B.csv`)

**H0:** Version B is not better than Version A (mean(B - A) <= 0; 10,000 sign flips, seed 0, one-sided).

| Metric | Mean A | Mean B | Mean Diff (B-A) | Effect Size (d) | One-sided p |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `judge_score` | 2.550 | 2.400 | -0.150 | -0.132 | 0.7829 |
| `cosine_sim` | 0.8406 | 0.7991 | -0.0415 | -0.224 | 0.7923 |

Fail to reject H0: Version B is not significantly better than Version A on either metric.

**Methodological Note:** The one-sided paired permutation test (10,000 sign flips) assumes that paired differences are symmetric under the null hypothesis. Effect size is reported as paired Cohen's dz, calculated as mean(B-A) divided by the standard deviation of paired differences.
