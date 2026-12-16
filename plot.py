# /// script
# requires-python = ">=3.10"
# dependencies = [
#   "matplotlib",
#   "pandas",
# ]
# ///
import matplotlib.pyplot as plt
import pandas as pd


def main() -> None:
    df = pd.read_csv("results/A.csv")
    df["judge_norm"] = df["judge_score"] / 5.0
    baseline = df[df["noise"] == "none"]

    fig, axes = plt.subplots(1, 2, figsize=(10, 4), sharey=True)
    for ax, ntype, title in zip(axes, ["char", "word"], ["Char Noise", "Word Noise"]):
        sub = pd.concat([baseline, df[df["noise"] == ntype]], ignore_index=True)
        grouped = sub.groupby("level")[["cosine_sim", "levenshtein_sim", "judge_norm"]].mean()
        x = grouped.index * 100
        ax.plot(x, grouped["cosine_sim"], marker="o", label="cosine_sim")
        ax.plot(x, grouped["levenshtein_sim"], marker="s", label="levenshtein_sim")
        ax.plot(x, grouped["judge_norm"], marker="^", label="judge_score/5")
        ax.set_title(title)
        ax.set_xlabel("Noise Level (%)")
        ax.set_xticks([0, 20, 40])
        ax.set_ylim(0, 1.05)
        ax.grid(True, alpha=0.3)
        ax.legend()

    axes[0].set_ylabel("Score (0-1)")
    fig.tight_layout()
    fig.savefig("results/noise-A.png", dpi=150)


if __name__ == "__main__":
    main()
