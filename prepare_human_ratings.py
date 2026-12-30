import csv
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent
samples_folder = ROOT / "results" / "samples"

settings = [
    "greedy",
    "sample_t1.0",
    "sample_t0.5",
    "sample_t1.5",
    "top_k5",
    "top_p0.9"
]

rows = []

for setting in settings:
    file_path = samples_folder / (setting + ".txt")

    lines = file_path.read_text(encoding="utf-8").splitlines()

    selected = lines[:20]

    for line in selected:
        rows.append([setting, line, "", ""])

random.Random(2027).shuffle(rows)

output_file = ROOT / "results" / "human_ratings.csv"

with open(output_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow([
        "setting",
        "announcement",
        "your_rating",
        "second_rater_rating"
    ])
    writer.writerows(rows)

print("Human rating sheet created.")
print("Total announcements:", len(rows))