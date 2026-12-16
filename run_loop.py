# /// script
# requires-python = ">=3.10"
# dependencies = [
#   "google-genai",
#   "model2vec",
#   "rapidfuzz",
#   "numpy",
# ]
# ///
import argparse
import csv
import json
import re
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from google import genai
from google.genai import types

from judge_tools import compute_metrics
from noise import char_noise, word_noise

GRID = [("none", 0.0), ("char", 0.2), ("char", 0.4), ("word", 0.2), ("word", 0.4)]
MODEL = "gemini-3.5-flash-lite"


def call_llm(client: genai.Client, system_prompt: str, user_text: str) -> tuple[str, int, int]:
    """Isolated single-turn generate_content call returning (text, in_tok, out_tok)."""
    for attempt in range(6):
        try:
            resp = client.models.generate_content(
                model=MODEL,
                contents=user_text,
                config=types.GenerateContentConfig(system_instruction=system_prompt, temperature=0.2),
            )
            usage = resp.usage_metadata
            return (resp.text or "").strip(), usage.prompt_token_count or 0, usage.candidates_token_count or 0
        except Exception as e:
            if ("429" in str(e) or "503" in str(e)) and attempt < 5:
                time.sleep(15 * (attempt + 1))
            else:
                raise


def extract_json(raw: str) -> dict:
    """Extract the first JSON object from the judge's response."""
    match = re.search(r"\{.*\}", raw, re.DOTALL)
    if not match:
        raise ValueError(f"No JSON found in judge response: {raw[:200]}")
    return json.loads(match.group(0))


def run_item(client: genai.Client, prompts: dict[str, str], text_path: Path, noise_type: str, level: float) -> dict:
    t0 = time.perf_counter()
    original = text_path.read_text(encoding="utf-8").strip()
    if noise_type == "char":
        noisy = char_noise(original, level, seed=42)
    elif noise_type == "word":
        noisy = word_noise(original, level, seed=42)
    else:
        noisy = original

    in_total = out_total = 0
    fr, i1, o1 = call_llm(client, prompts["fr"], noisy)
    he, i2, o2 = call_llm(client, prompts["he"], fr)
    final, i3, o3 = call_llm(client, prompts["en"], he)
    in_total += i1 + i2 + i3
    out_total += o1 + o2 + o3

    metrics = compute_metrics(original, final)
    judge_input = (
        f"ORIGINAL:\n{original}\n\nFINAL:\n{final}\n\n"
        f"METRICS: cosine_sim={metrics['cosine_sim']}, levenshtein_sim={metrics['levenshtein_sim']}"
    )
    judge_raw, i4, o4 = call_llm(client, prompts["judge"], judge_input)
    in_total += i4
    out_total += o4
    judge = extract_json(judge_raw)

    elapsed = round(time.perf_counter() - t0, 2)
    cost = round((in_total * 0.15 + out_total * 0.60) / 1_000_000, 6)
    item_id = f"{text_path.stem}_{noise_type}_{int(level * 100)}"
    return {
        "log": {
            "id": item_id, "text": text_path.stem, "noise": noise_type, "level": level,
            "original": original, "noisy": noisy, "fr": fr, "he": he, "final": final, "judge": judge,
        },
        "csv": {
            "id": item_id, "text": text_path.stem, "noise": noise_type, "level": level,
            "cosine_sim": metrics["cosine_sim"], "levenshtein_sim": metrics["levenshtein_sim"],
            "judge_score": judge["score"], "meaning_preserved": judge["meaning_preserved"],
            "input_tokens": in_total, "output_tokens": out_total, "cost_usd": cost, "seconds": elapsed,
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--version", required=True)
    args = parser.parse_args()
    v = args.version

    prompts = {
        "fr": Path(f"versions/{v}/translator-fr.md").read_text(encoding="utf-8").strip(),
        "he": Path(f"versions/{v}/translator-he.md").read_text(encoding="utf-8").strip(),
        "en": Path(f"versions/{v}/translator-en.md").read_text(encoding="utf-8").strip(),
        "judge": Path("versions/judge.md").read_text(encoding="utf-8").strip(),
    }
    client = genai.Client()
    texts = sorted(Path("texts").glob("t*.txt"))
    tasks = [(t, n, lvl) for t in texts for n, lvl in GRID]

    results = []
    with ThreadPoolExecutor(max_workers=4) as pool:
        futs = [pool.submit(run_item, client, prompts, t, n, lvl) for t, n, lvl in tasks]
        for fut in as_completed(futs):
            results.append(fut.result())

    results.sort(key=lambda r: r["csv"]["id"])
    Path("runs").mkdir(exist_ok=True)
    Path("results").mkdir(exist_ok=True)

    with Path(f"runs/log-{v}.jsonl").open("w", encoding="utf-8") as f:
        for r in results:
            f.write(json.dumps(r["log"], ensure_ascii=False) + "\n")

    fields = [
        "id", "text", "noise", "level", "cosine_sim", "levenshtein_sim",
        "judge_score", "meaning_preserved", "input_tokens", "output_tokens", "cost_usd", "seconds",
    ]
    with Path(f"results/{v}.csv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(r["csv"] for r in results)


if __name__ == "__main__":
    main()
