
import csv
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from tinygen.fact_check import check_announcement, load_facts
from tinygen.metrics import copy_rate, distinct_n
from tinygen.ngram import NGramModel, clean_corpus, generate

SEED = 2027
N_SAMPLES = 200

DECODING = [
    ("greedy", dict(strategy="greedy")),
    ("sample_t1.0", dict(strategy="sample", temperature=1.0)),
    ("sample_t0.5", dict(strategy="sample", temperature=0.5)),
    ("sample_t1.5", dict(strategy="sample", temperature=1.5)),
    ("top_k5", dict(strategy="sample", top_k=5)),
    ("top_p0.9", dict(strategy="sample", top_p=0.9)),
]


def main():
    out = ROOT / "results" / "extra"
    (out / "samples").mkdir(parents=True, exist_ok=True)

    raw = (ROOT / "data" / "announcements_train.txt").read_text(
        encoding="utf-8"
    ).splitlines()

    train = clean_corpus(raw)
    train_set = set(train)

    # Extra experiment: use a 4-gram model
    model = NGramModel(n=4, k=0.01).fit(train)

    facts = load_facts(ROOT / "data" / "timetable_facts.csv")

    with open(out / "generation_metrics.csv", "w",
              newline="", encoding="utf-8") as fh:

        w = csv.writer(fh)
        w.writerow([
            "setting", "samples", "distinct_2", "copy_rate",
            "valid", "impossible", "no_claim", "hallucination_rate"
        ])

        for name, kw in DECODING:
            rng = random.Random(SEED)

            lines = [
                generate(model, rng, **kw)
                for _ in range(N_SAMPLES)
            ]

            (out / "samples" / f"{name}.txt").write_text(
                "\n".join(lines) + "\n",
                encoding="utf-8"
            )

            verdicts = [
                check_announcement(line, facts)
                for line in lines
            ]

            valid = verdicts.count("valid")
            impossible = verdicts.count("impossible")
            no_claim = verdicts.count("no_claim")

            hallucination = (
                impossible / (valid + impossible)
                if valid + impossible else 0.0
            )

            diversity = distinct_n(lines, 2)
            copying = copy_rate(lines, train_set)

            w.writerow([
                name, N_SAMPLES, round(diversity, 4),
                round(copying, 4), valid, impossible,
                no_claim, round(hallucination, 4)
            ])

            print(
                f"{name}: distinct-2 {diversity:.3f}, "
                f"copy {copying:.3f}, "
                f"valid {valid}, impossible {impossible}, "
                f"no_claim {no_claim}, "
                f"hallucination {hallucination:.3f}"
            )

    print("Extra experiment completed. See results/extra/")


if __name__ == "__main__":
    main()
