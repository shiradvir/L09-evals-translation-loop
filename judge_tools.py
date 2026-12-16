# /// script
# requires-python = ">=3.10"
# dependencies = [
#   "model2vec",
#   "rapidfuzz",
#   "numpy",
# ]
# ///
import argparse
import json
from pathlib import Path

import numpy as np
from model2vec import StaticModel
from rapidfuzz.distance import Levenshtein


def _get_model():
    global _MODEL
    if _MODEL is None:
        _MODEL = StaticModel.from_pretrained("minishlab/potion-base-8M")
    return _MODEL

def compute_metrics(text_a: str, text_b: str) -> dict[str, float]:
    """Compute normalized Levenshtein similarity and cosine similarity/distance."""
    lev_sim = float(Levenshtein.normalized_similarity(text_a, text_b))
    _MODEL = None
    embs = _get_model().encode([text_a, text_b])
    v1, v2 = embs[0], embs[1]
    denom = float(np.linalg.norm(v1) * np.linalg.norm(v2))
    cos_sim = float(np.dot(v1, v2) / denom) if denom > 0 else 0.0
    cos_dist = 1.0 - cos_sim
    return {
        "levenshtein_sim": round(lev_sim, 4),
        "cosine_sim": round(cos_sim, 4),
        "cosine_dist": round(cos_dist, 4),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Compare two UTF-8 text files.")
    parser.add_argument("file_a", type=Path)
    parser.add_argument("file_b", type=Path)
    args = parser.parse_args()

    text_a = args.file_a.read_text(encoding="utf-8").strip()
    text_b = args.file_b.read_text(encoding="utf-8").strip()
    print(json.dumps(compute_metrics(text_a, text_b)))


if __name__ == "__main__":
    main()

