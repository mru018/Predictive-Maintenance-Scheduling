"""
Experiment 02: Baseline Failure Probability Model

Estimates the probability of engine failure
within the next 30 operating cycles.

Training and evaluation are separated by engine
to prevent data leakage between the two groups.
"""

import csv
import random
from pathlib import Path

DATA_FILE = (
    Path(__file__).resolve().parent
    / "data" / "processed_FD001.csv"
)

HORIZON = 30
SEED = 42

with DATA_FILE.open("r") as file:
    rows = [
        (
            int(r["engine_id"]),
            int(r["cycle"]),
            int(r["remaining_useful_life"])
        )
        for r in csv.DictReader(file)
    ]

# Split by engine, not individual observation
engines = sorted({r[0] for r in rows})
random.Random(SEED).shuffle(engines)

split = int(0.8 * len(engines))
train_ids = set(engines[:split])
test_ids = set(engines[split:])

train = [
    r for r in rows
    if r[0] in train_ids and r[2] > 0
]

test = [
    r for r in rows
    if r[0] in test_ids and r[2] > 0
]

# Estimate failure probability from training lifetimes
lifetimes = {}

for engine, cycle, rul in train:
    lifetimes[engine] = cycle + rul

global_risk = sum(
    rul <= HORIZON for _, _, rul in train
) / len(train)


def predict_failure(cycle):
    at_risk = [
        life for life in lifetimes.values()
        if life > cycle
    ]

    if not at_risk:
        return global_risk

    failures = sum(
        life <= cycle + HORIZON
        for life in at_risk
    )

    # Laplace smoothing
    return (failures + 1) / (len(at_risk) + 2)


# Evaluate on held-out engines
predictions = []

for engine, cycle, rul in test:
    probability = predict_failure(cycle)
    actual = int(rul <= HORIZON)
    predictions.append((probability, actual))

# Brier score: lower is better
brier_score = sum(
    (p - y) ** 2 for p, y in predictions
) / len(predictions)

constant_score = sum(
    (global_risk - y) ** 2
    for _, y in predictions
) / len(predictions)

print("FD001 Baseline Model Results")
print(f"Training engines: {len(train_ids)}")
print(f"Testing engines: {len(test_ids)}")
print(f"Prediction horizon: {HORIZON} cycles")
print(f"Constant baseline Brier score: {constant_score:.4f}")
print(f"Age-based model Brier score: {brier_score:.4f}")