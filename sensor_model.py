"""
Experiment 03: Sensor-Based Failure Prediction

Compares age-only logistic regression with
age-and-sensor logistic regression on held-out engines.
"""

import csv
import math
import random
from pathlib import Path
from statistics import mean, pstdev

DATA_FILE = (
    Path(__file__).resolve().parent
    / "data" / "processed_FD001.csv"
)

HORIZON = 30
SEED = 42
EPOCHS = 150
LEARNING_RATE = 0.1
REGULARIZATION = 0.01

with DATA_FILE.open("r") as file:
    rows = list(csv.DictReader(file))

# Preserve the previous engine-level split
engines = sorted({
    int(r["engine_id"]) for r in rows
})

random.Random(SEED).shuffle(engines)
split = int(0.8 * len(engines))

train_ids = set(engines[:split])
test_ids = set(engines[split:])

train = [
    r for r in rows
    if int(r["engine_id"]) in train_ids
    and int(r["remaining_useful_life"]) > 0
]

test = [
    r for r in rows
    if int(r["engine_id"]) in test_ids
    and int(r["remaining_useful_life"]) > 0
]


def sigmoid(z):
    z = max(-35, min(35, z))
    return 1 / (1 + math.exp(-z))


def fit_and_evaluate(features):

    # Calculate scaling parameters on training data only
    centers = [
        mean(float(r[f]) for r in train)
        for f in features
    ]

    scales = [
        max(pstdev(float(r[f]) for r in train), 1e-8)
        for f in features
    ]

    def transform(row):
        return [1.0] + [
            (float(row[f]) - m) / s
            for f, m, s in zip(
                features, centers, scales
            )
        ]

    def target(row):
        return int(
            int(row["remaining_useful_life"]) <= HORIZON
        )

    X = [transform(r) for r in train]
    y = [target(r) for r in train]

    weights = [0.0] * len(X[0])

    # Train logistic regression by gradient descent
    for epoch in range(EPOCHS):
        gradient = [0.0] * len(weights)

        for x, actual in zip(X, y):
            probability = sigmoid(
                sum(w * v for w, v in zip(weights, x))
            )

            error = probability - actual

            for j, value in enumerate(x):
                gradient[j] += error * value

        for j in range(len(weights)):
            penalty = (
                REGULARIZATION * weights[j] if j else 0
            )

            weights[j] -= LEARNING_RATE * (
                gradient[j] / len(X) + penalty
            )

    # Evaluate on previously unseen engines
    predictions = [
        sigmoid(
            sum(w * v for w, v in zip(weights, transform(r)))
        )
        for r in test
    ]

    score = mean(
        (p - target(r)) ** 2
        for p, r in zip(predictions, test)
    )

    return score, predictions


# Model 1: Equipment age only
age_score, _ = fit_and_evaluate(["cycle"])

# Model 2: Equipment age and sensor measurements
sensor_features = ["cycle"] + [
    f"sensor_{i}" for i in range(1, 22)
]

sensor_score, sensor_predictions = fit_and_evaluate(
    sensor_features
)

print("Sensor-Based Failure Prediction Results")
print(f"Training engines: {len(train_ids)}")
print(f"Testing engines: {len(test_ids)}")
print(f"Prediction horizon: {HORIZON} cycles")
print(f"Age-only logistic Brier score: {age_score:.4f}")
print(f"Age-and-sensor Brier score: {sensor_score:.4f}")

improvement = 100 * (age_score - sensor_score) / age_score

print(f"Relative Brier score reduction: {improvement:.2f}%")

# Export predictions for maintenance optimization

_, age_predictions = fit_and_evaluate(["cycle"])

OUTPUT_FILE = DATA_FILE.parent / "failure_predictions.csv"

with OUTPUT_FILE.open("w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "engine_id",
        "cycle",
        "age_based_probability",
        "sensor_based_probability",
        "failure_within_30_cycles"
    ])

    for row, age_p, sensor_p in zip(
        test, age_predictions, sensor_predictions
    ):
        writer.writerow([
            row["engine_id"],
            row["cycle"],
            age_p,
            sensor_p,
            int(int(row["remaining_useful_life"]) <= HORIZON)
        ])

print(f"Predictions exported to: {OUTPUT_FILE}")