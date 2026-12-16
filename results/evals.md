# L08 Evals Summary

## 1. Setup
Evaluated an isolated 3-step round-trip translation pipeline (`EN → FR → HE → EN`) using `gemini-3.5-flash-lite` (`temperature=0.2`) across 4 Technology Management texts (`t1..t4`) and 5 input noise conditions (`none 0%`, `char 20%/40%`, `word 20%/40%`, seed 42; 20 runs per prompt version). Compared baseline prompt [A.csv](A.csv) against entity-checking prompt [B.csv](B.csv), visualized degradation in [noise-A.png](noise-A.png), validated metrics against human labels in [confusion.md](confusion.md), and tested significance in [ab.md](ab.md).

## 2. Results
| Version | Mean `judge_score` (1–5) | Mean `cosine_sim` | Mean `levenshtein_sim` | Total Tokens (In / Out) | Total Cost |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **A** | 2.550 | 0.8406 | 0.592 | 14,829 / 8,746 | $0.00747 |
| **B** | 2.400 | 0.7991 | — | 16,267 / 8,092 | $0.00730 |

- **Human Agreement ([confusion.md](confusion.md)):** LLM `meaning_preserved` achieved 0.80 accuracy (Precision 0.67, Recall 1.00), outperforming `cosine_sim >= 0.85` (0.50 accuracy).
- **A/B Test ([ab.md](ab.md)):** Fail to reject H0 (`judge_score` diff = -0.150, p = 0.7829; `cosine_sim` diff = -0.0415, p = 0.7923).

## 3. When Each Metric Lies
- **`levenshtein_sim`:** Lies when valid paraphrasing or synonym substitution preserves meaning despite low character-level overlap.
- **`cosine_sim`:** Lies when negations, numbers, or entity names flip while topical vocabulary remains nearly identical.
- **`judge_score`:** Lies when the LLM judge is overly lenient on subtle omissions or hallucinates strictness on stylistic differences (2 FP vs human labels).

## 4. 10/90 Audit (Product vs. Testing)
- **Product (A + B combined, 40 runs × 3 translators + 1 judge = 160 calls):** Total across both CSVs is 31,096 input tokens, 16,838 output tokens, and **$0.01477** total API cost (~75% translator product calls, ~25% judge testing calls, with 100% of this run spent on evaluation).

## 5. Limits
- **4 texts:** Small sample of ~60-word Technology Management passages limits domain generalization.
- **10 human labels:** Confusion matrix is based on 10 sampled rows, giving wide confidence intervals.
- **1 repeat:** Single run per `(text, noise, level)` with `temperature=0.2` does not capture generation variance.

