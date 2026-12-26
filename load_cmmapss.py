"""
NASA C-MAPSS FD001 Data Preprocessing

Loads engine degradation measurements, validates
the dataset, and calculates Remaining Useful Life
(RUL) for each training observation.
"""

import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

INPUT_FILE = DATA_DIR / "train_FD001.txt"
OUTPUT_FILE = DATA_DIR / "processed_FD001.csv"

columns = [
    "engine_id",
    "cycle",
    "operating_setting_1",
    "operating_setting_2",
    "operating_setting_3",
] + [f"sensor_{i}" for i in range(1, 22)]

rows = []
last_cycle = {}

# Load and validate the raw dataset
with INPUT_FILE.open("r") as file:
    for line_number, line in enumerate(file, start=1):
        values = line.split()

        if not values:
            continue

        if len(values) != 26:
            raise ValueError(
                f"Invalid column count at line {line_number}"
            )

        engine_id = int(values[0])
        cycle = int(values[1])

        row = [engine_id, cycle] + [
            float(value) for value in values[2:]
        ]

        rows.append(row)

        last_cycle[engine_id] = max(
            last_cycle.get(engine_id, 0), cycle
        )

if not rows:
    raise ValueError("The dataset is empty.")

# Calculate Remaining Useful Life
with OUTPUT_FILE.open("w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(columns + ["remaining_useful_life"])

    for row in rows:
        engine_id, cycle = row[:2]
        rul = last_cycle[engine_id] - cycle
        writer.writerow(row + [rul])

# Dataset summary
print("C-MAPSS FD001 preprocessing completed.")
print(f"Total engines: {len(last_cycle)}")
print(f"Total observations: {len(rows)}")
print(f"Original features: {len(columns)}")
print("Remaining Useful Life calculated successfully.")
print(f"Processed dataset saved to: {OUTPUT_FILE}")