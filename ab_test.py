# /// script
# requires-python = ">=3.10"
# dependencies = [
#   "pandas",
#   "numpy",
# ]
# ///
import numpy as np
import pandas as pd


def perm_test(a_vals: np.ndarray, b_vals: np.ndarray, n_perm: int = 10000, seed: int = 0) -> dict:
    rng = np.random.default_rng(seed)
    diff = b_vals - a_vals
    obs = float(np.mean(diff))
    sd = float(np.std(diff, ddof=1))
    effect = obs / sd if sd > 0 else 0.0
    signs = rng.choice([-1.0, 1.0], size=(n_perm, len(diff)))
    perm_means = (signs * diff).mean(axis=1)
    p_val = float(np.mean(perm_means >= obs))
    return {"mean_a": float(np.mean(a_vals)), "mean_b": float(np.mean(b_vals)), "diff": obs, "effect": effect, "p": p_val}


def main() -> None:
    a = pd.read_csv("results/A.csv")
    b = pd.read_csv("results/B.csv")
    df = a.merge(b, on=["text", "noise", "level"], suffixes=("_a", "_b"))

    r_judge = perm_test(df["judge_score_a"].to_numpy(float), df["judge_score_b"].to_numpy(float))
    r_cos = perm_test(df["cosine_sim_a"].to_numpy(float), df["cosine_sim_b"].to_numpy(float))

    sig = r_judge["p"] < 0.05 or r_cos["p"] < 0.05
    conclusion = (
        "Reject H0: Version B shows a statistically significant improvement over Version A."
        if sig
        else "Fail to reject H0: Version B is not significantly better than Version A on either metric."
    )
    lines = [
        "# A/B Paired Permutation Test (`results/A.csv` vs `results/B.csv`)\n",
        "**H0:** Version B is not better than Version A (mean(B - A) <= 0; 10,000 sign flips, seed 0, one-sided).\n",
        "| Metric | Mean A | Mean B | Mean Diff (B-A) | Effect Size (d) | One-sided p |",
        "| :--- | :---: | :---: | :---: | :---: | :---: |",
        f"| `judge_score` | {r_judge['mean_a']:.3f} | {r_judge['mean_b']:.3f} | {r_judge['diff']:+.3f} | {r_judge['effect']:+.3f} | {r_judge['p']:.4f} |",
        f"| `cosine_sim` | {r_cos['mean_a']:.4f} | {r_cos['mean_b']:.4f} | {r_cos['diff']:+.4f} | {r_cos['effect']:+.3f} | {r_cos['p']:.4f} |",
        f"\n{conclusion}",
    ]
    with open("results/ab.md", "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
