from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from tinygen.fact_check import check_announcement, load_facts

facts = load_facts(ROOT / "data" / "timetable_facts.csv")

settings = [
    "greedy",
    "sample_t1.0",
    "sample_t0.5",
    "sample_t1.5",
    "top_k5",
    "top_p0.9"
]

for setting in settings:
    path = ROOT / "results" / "samples" / (setting + ".txt")
    lines = path.read_text(encoding="utf-8").splitlines()

    valid_line = None
    impossible_line = None

    for line in lines:
        verdict = check_announcement(line, facts)

        if verdict == "valid" and valid_line is None:
            valid_line = line

        if verdict == "impossible" and impossible_line is None:
            impossible_line = line

    print("\nSetting:", setting)
    print("VALID:", valid_line)
    print("IMPOSSIBLE:", impossible_line)