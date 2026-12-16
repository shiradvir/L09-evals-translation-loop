import argparse
import random
import re
import string
from pathlib import Path


def char_noise(text: str, level: float, seed: int) -> str:
    """Inject deterministic character-level noise while preserving punctuation."""
    rng = random.Random(seed)
    out = []
    for ch in text:
        if ch.isalnum() and rng.random() < level:
            op = rng.choice(["sub", "drop", "swap"])
            if op == "sub":
                pool = string.ascii_lowercase if ch.isalpha() else string.digits
                out.append(rng.choice(pool))
            elif op == "swap" and out and out[-1].isalnum():
                out[-1], ch = ch, out[-1]
                out.append(ch)
            # "drop" omits the character
        else:
            out.append(ch)
    return "".join(out)


def word_noise(text: str, level: float, seed: int) -> str:
    """Inject deterministic word-level noise while preserving punctuation."""
    rng = random.Random(seed)
    tokens = re.findall(r"\w+|\W+", text)
    word_indices = [i for i, tok in enumerate(tokens) if tok.isalnum()]
    for idx in word_indices:
        if rng.random() < level and len(word_indices) > 1:
            other = rng.choice(word_indices)
            tokens[idx], tokens[other] = tokens[other], tokens[idx]
    return "".join(tokens)


def main() -> None:
    parser = argparse.ArgumentParser(description="Inject deterministic noise into text.")
    parser.add_argument("file", type=Path, help="Input UTF-8 text file")
    parser.add_argument("--type", choices=["char", "word"], required=True)
    parser.add_argument("--level", type=float, default=0.2)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    text = args.file.read_text(encoding="utf-8")
    fn = char_noise if args.type == "char" else word_noise
    print(fn(text, args.level, args.seed))


if __name__ == "__main__":
    main()

