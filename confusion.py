# /// script
# requires-python = ">=3.10"
# dependencies = [
#   "pandas",
#   "matplotlib",
# ]
# ///
import matplotlib.pyplot as plt
import pandas as pd


def calc_metrics(y_true: pd.Series, y_pred: pd.Series) -> dict:
    tp = int(((y_true == True) & (y_pred == True)).sum())
    fp = int(((y_true == False) & (y_pred == True)).sum())
    fn = int(((y_true == True) & (y_pred == False)).sum())
    tn = int(((y_true == False) & (y_pred == False)).sum())
    total = tp + fp + fn + tn
    acc = (tp + tn) / total if total else 0.0
    prec = tp / (tp + fp) if (tp + fp) else 0.0
    rec = tp / (tp + fn) if (tp + fn) else 0.0
    return {"TP": tp, "FP": fp, "FN": fn, "TN": tn, "Accuracy": acc, "Precision": prec, "Recall": rec}


def to_bool(val) -> bool:
    return str(val).strip().lower() in {"1", "true", "yes", "y", "kept"}


def main() -> None:
    human = pd.read_csv("results/human.csv")
    a = pd.read_csv("results/A.csv")
    df = human.merge(a, on="id", how="inner")

    y_true = df["human_kept"].apply(to_bool)
    y_judge = df["meaning_preserved"].apply(to_bool)
    y_cos = df["cosine_sim"] >= 0.85

    m_judge = calc_metrics(y_true, y_judge)
    m_cos = calc_metrics(y_true, y_cos)

    fig, axes = plt.subplots(1, 2, figsize=(8, 3.5))
    for ax, m, title in zip(axes, [m_judge, m_cos], ["LLM Judge (meaning_preserved)", "Cosine Sim >= 0.85"]):
        mat = [[m["TP"], m["FN"]], [m["FP"], m["TN"]]]
        ax.imshow(mat, cmap="Blues")
        ax.set_xticks([0, 1], ["Pred +", "Pred -"])
        ax.set_yticks([0, 1], ["True +", "True -"])
        ax.set_title(title)
        for i in range(2):
            for j in range(2):
                ax.text(j, i, str(mat[i][j]), ha="center", va="center", color="black", fontsize=14)
    fig.tight_layout()
    fig.savefig("results/confusion.png", dpi=150)

    winner = "LLM Judge" if m_judge["Accuracy"] >= m_cos["Accuracy"] else "Cosine Sim >= 0.85"
    lines = [
        "# Confusion Matrix (`results/human.csv` vs `results/A.csv`)\n",
        "| Judge | TP | FP | FN | TN | Accuracy | Precision | Recall |",
        "| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
        f"| LLM `meaning_preserved` | {m_judge['TP']} | {m_judge['FP']} | {m_judge['FN']} | {m_judge['TN']} | {m_judge['Accuracy']:.2f} | {m_judge['Precision']:.2f} | {m_judge['Recall']:.2f} |",
        f"| `cosine_sim >= 0.85` | {m_cos['TP']} | {m_cos['FP']} | {m_cos['FN']} | {m_cos['TN']} | {m_cos['Accuracy']:.2f} | {m_cos['Precision']:.2f} | {m_cos['Recall']:.2f} |",
        f"\n{winner} agrees more closely with human judgments on meaning preservation.",
    ]
    with open("results/confusion.md", "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
