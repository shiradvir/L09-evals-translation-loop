# Confusion Matrix (`results/human.csv` vs `results/A.csv`)

| Judge | TP | FP | FN | TN | Accuracy | Precision | Recall |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| LLM `meaning_preserved` | 4 | 2 | 0 | 4 | 0.80 | 0.67 | 1.00 |
| `cosine_sim >= 0.85` | 2 | 3 | 2 | 3 | 0.50 | 0.40 | 0.50 |

LLM Judge agrees more closely with human judgments on meaning preservation.
