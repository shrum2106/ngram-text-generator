
import csv
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
file_path = ROOT / "results" / "human_ratings.csv"

ratings = defaultdict(list)

with open(file_path, "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        setting = row["setting"]
        rating = row["your_rating"].strip().lower()

        if rating == "make sense":
            rating = "makes sense"

        ratings[setting].append(rating)

print("HUMAN EVALUATION SUMMARY")
print("-" * 45)

for setting, values in sorted(ratings.items()):
    print("\nSetting:", setting)
    print("Makes sense:", values.count("makes sense"))
    print("Almost:", values.count("almost"))
    print("Nonsense:", values.count("nonsense"))
    print("Total:", len(values))

