import csv
import json
import random
from pathlib import Path


def main() -> None:
    rng = random.Random(1)
    with Path("results/A.csv").open("r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    noise40 = [r for r in rows if float(r["level"]) == 0.4]
    other = [r for r in rows if float(r["level"]) != 0.4]
    picked = rng.sample(noise40, 4) + rng.sample(other, 6)
    rng.shuffle(picked)

    logs = {}
    with Path("runs/log-A.jsonl").open("r", encoding="utf-8") as f:
        for line in f:
            rec = json.loads(line)
            logs[rec["id"]] = rec

    with Path("results/human.csv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["id", "original", "final", "human_kept"])
        writer.writeheader()
        for r in picked:
            rec = logs[r["id"]]
            writer.writerow({
                "id": r["id"],
                "original": rec["original"],
                "final": rec["final"],
                "human_kept": "",
            })


if __name__ == "__main__":
    main()
