# L08 Translation Loop Evaluation | הערכת לולאת תרגום (L08)

An isolated 3-step round-trip translation evaluation (`EN → FR → HE → EN`) using `gemini-3.5-flash-lite` (`temperature=0.2`) across 4 Technology Management texts (`texts/t1.txt`–`t4.txt`) and 5 input noise conditions (`none 0%`, `char 20%/40%`, `word 20%/40%`, seed 42).

הערכה מבודדת של לולאת תרגום תלת-שלבית (`EN → FR → HE → EN`) באמצעות `gemini-3.5-flash-lite` (`temperature=0.2`) על פני 4 טקסטים בניהול טכנולוגיה (`texts/t1.txt`–`t4.txt`) ו-5 תנאי רעש (`none 0%`, `char 20%/40%`, `word 20%/40%`, seed 42).

## Reports & Artifacts | דוחות ותוצרים
- **Full Evaluation Summary | סיכום הערכה מלא:** [results/evals.md](results/evals.md)
- **Human Agreement & Confusion Matrix | התאמה לאנושי ומטריצת בלבול:** [results/confusion.md](results/confusion.md)
- **A/B Permutation Test (Version A vs. B) | מבחן פרמוטציה A/B:** [results/ab.md](results/ab.md)

---

## Checkpoints | אבני דרך

### Step 4: Context Leak Demo (`runs/t1-loop.md`)
![Step 4 Context Leak](screenshots/step4-leak.png)

- **English:** Demonstrates why translation steps must be isolated. In a single shared session, the model remembers the original English text and reproduces it verbatim (context leak), whereas isolated blind steps produce natural lexical shifts (`decentralized` → `distributed`, `squads` → `teams`).
- **עברית:** מדגים מדוע יש לבודד את שלבי התרגום. בסשן משותף המודל זוכר את הטקסט האנגלי המקורי ומשחזר אותו מילה במילה (דליפת הקשר), בעוד שבשלבים מבודדים מתקבלים שינויים לקסיקליים טבעיים.

### Step 6: Deterministic Similarity Metrics (`judge_tools.py`)
![Step 6 Metrics](screenshots/step6-metrics.png)

- **English:** Compares `ORIG` against `R1` (paraphrase) and `R3` (negation/name flip). `cosine_sim` stays high for `R1` (0.9683) and drops for `R3` (0.8142), while `levenshtein_sim` is ~0.73–0.76 for both—showing that character edit distance alone cannot distinguish paraphrasing from factual corruption.
- **עברית:** משווה את `ORIG` מול `R1` (פרפרזה) ו-`R3` (היפוך שלילה ושם). מדד `cosine_sim` נשאר גבוה ב-`R1` (0.9683) ויורד ב-`R3` (0.8142), בעוד `levenshtein_sim` דומה בשניהם (~0.73–0.76)—מה שמראה שמרחק עריכה לבדו אינו מבחין בין פרפרזה לשיבוש עובדתי.

### Step 8: Version A Grid Results (`results/A.csv`)
![Step 8 Results A](screenshots/step8-results-A.png)

- **English:** 20 isolated runs (`t1..t4` × 5 noise conditions) cost $0.00747 (14,829 input / 8,746 output tokens), achieving mean `cosine_sim` = 0.841, `levenshtein_sim` = 0.592, and `judge_score` = 2.55 / 5.
- **עברית:** 20 הרצות מבודדות (`t1..t4` × 5 תנאי רעש) עלו $0.00747 (14,829 טוקני קלט / 8,746 טוקני פלט), עם ממוצעים של `cosine_sim` = 0.841, `levenshtein_sim` = 0.592 ו-`judge_score` = 2.55 / 5.

### Step 10: Human Agreement & Confusion Matrix (`results/confusion.md`)
![Step 10 Confusion](screenshots/step10-confusion.png)

- **English:** Against 10 human-labeled samples (`results/human.csv`), the LLM judge (`meaning_preserved`) achieved 0.80 accuracy (TP=4, FP=2, FN=0, TN=4; Precision=0.67, Recall=1.00), outperforming `cosine_sim >= 0.85` (0.50 accuracy; TP=2, FP=3, FN=2, TN=3).
- **עברית:** מול 10 דוגמאות מתויגות אנושית (`results/human.csv`), השופט המבוסס LLM השיג דיוק של 0.80 (TP=4, FP=2, FN=0, TN=4; Precision=0.67, Recall=1.00), ועקף את הסף `cosine_sim >= 0.85` (דיוק 0.50).

### Step 11: A/B Paired Permutation Test (`results/ab.md`)
![Step 11 A/B Test](screenshots/step11-ab.png)

- **English:** Testing H0 (Version B ≤ Version A) with 10,000 sign flips (seed 0) yielded `judge_score` diff = -0.150 (p = 0.7829) and `cosine_sim` diff = -0.0415 (p = 0.7923). We fail to reject H0: the entity-checking prompt (Version B) did not improve over Version A.
- **עברית:** בדיקת השערת האפס (גרסה B אינה טובה מגרסה A) עם 10,000 היפוכי סימן הניבה הפרש `judge_score` של -0.150 (p = 0.7829) והפרש `cosine_sim` של -0.0415 (p = 0.7923). לא ניתן לדחות את H0: גרסה B לא שיפרה את הביצועים.

---

## Visual Summary | סיכום חזותי

### Noise Degradation Curve (Version A) | עקומת דעיכת רעש
![Noise Curve](results/noise-A.png)

- **English:** `judge_score/5` drops sharply from 1.00 at 0% noise to 0.35–0.45 at 20–40% noise, while `cosine_sim` remains high (0.727–0.883), illustrating that embedding similarity overestimates quality under input corruption.
- **עברית:** ציון השופט (`judge_score/5`) צונח מ-1.00 ברעש 0% ל-0.35–0.45 ברעש 20–40%, בעוד `cosine_sim` נשאר גבוה (0.727–0.883)—אינדיקציה שדמיון וקטורי מפריז בהערכת האיכות תחת רעש.

### Human Agreement Confusion Matrix | מטריצת בלבול
![Confusion Matrix](results/confusion.png)

---

## Reproducing the Experiment

1. **Prerequisites & API Key:** Install `uv` (Python 3.11+) and set `GEMINI_API_KEY` in your environment.
2. **Run Evaluation Loops:** `uv run run_loop.py --version A` and `uv run run_loop.py --version B`
3. **Plot & Sample Human Labels:** `uv run plot.py` and `uv run sample_human.py`
4. **Confusion Matrix & A/B Permutation Test:** `uv run confusion.py` and `uv run ab_test.py`

