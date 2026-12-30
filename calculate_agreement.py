
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
file_path = ROOT / "results" / "human_ratings.csv"

total = 0
same = 0

with open(file_path, "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        your_rating = row["your_rating"].strip().lower()
        second_rating = row["second_rater_rating"].strip().lower()

        if your_rating and second_rating:
            total += 1

            if your_rating == second_rating:
                same += 1

if total == 0:
    print("No matching ratings found.")
else:
    agreement = (same / total) * 100

    print("Total compared ratings:", total)
    print("Matching ratings:", same)
    print("Agreement percentage:", round(agreement, 2), "%")
