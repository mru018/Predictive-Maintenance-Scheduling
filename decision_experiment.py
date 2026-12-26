"""
Experiment 04: From Prediction to Decision

Investigates whether improved failure prediction
translates into lower maintenance costs under
budget and workforce constraints.

Economic parameters and maintenance effectiveness
are hypothetical scenario assumptions.
"""

import csv
import random
from pathlib import Path
from itertools import combinations

DATA_DIR = Path(__file__).resolve().parent / "data"
INPUT_FILE = DATA_DIR / "failure_predictions.csv"
OUTPUT_FILE = DATA_DIR / "decision_results.csv"

DECISION_CYCLE = 100
BUDGET = 3000
MAX_JOBS = 3
MAINTENANCE_EFFECTIVENESS = 0.85
SEED = 2027

with INPUT_FILE.open("r") as file:
    rows = list(csv.DictReader(file))

# Assign reproducible hypothetical economic parameters
rng = random.Random(SEED)

engine_ids = sorted({
    int(r["engine_id"]) for r in rows
})

costs = {
    engine: (
        rng.randint(600, 1400),
        rng.randint(3000, 10000)
    )
    for engine in engine_ids
}

# Select a common decision point
fleet = []

for row in rows:
    if int(row["cycle"]) != DECISION_CYCLE:
        continue

    engine = int(row["engine_id"])
    maintenance_cost, failure_cost = costs[engine]

    fleet.append({
        "id": engine,
        "age_risk": float(row["age_based_probability"]),
        "sensor_risk": float(row["sensor_based_probability"]),
        "actual": int(row["failure_within_30_cycles"]),
        "maintenance_cost": maintenance_cost,
        "failure_cost": failure_cost
    })

if not fleet:
    raise ValueError("No engines at the selected decision cycle.")


def spending(selection):
    return sum(a["maintenance_cost"] for a in selection)


def feasible(selection):
    return (
        len(selection) <= MAX_JOBS
        and spending(selection) <= BUDGET
    )


def predicted_cost(selection, risk):
    selected_ids = {a["id"] for a in selection}

    return spending(selection) + sum(
        a[risk] * a["failure_cost"] *
        (
            1 - MAINTENANCE_EFFECTIVENESS
            if a["id"] in selected_ids else 1
        )
        for a in fleet
    )


def risk_first(risk):
    selected = []

    for asset in sorted(
        fleet, key=lambda a: a[risk], reverse=True
    ):
        if feasible(selected + [asset]):
            selected.append(asset)

    return selected


def optimize(risk):
    candidates = [
        selection
        for n in range(MAX_JOBS + 1)
        for selection in combinations(fleet, n)
        if feasible(selection)
    ]

    return min(
        candidates,
        key=lambda selection: predicted_cost(selection, risk)
    )


def evaluated_cost(selection):
    # Counterfactual cost proxy based on simulated
    # failure outcomes and assumed maintenance effects
    selected_ids = {a["id"] for a in selection}

    return spending(selection) + sum(
        a["actual"] * a["failure_cost"] *
        (
            1 - MAINTENANCE_EFFECTIVENESS
            if a["id"] in selected_ids else 1
        )
        for a in fleet
    )


strategies = {
    "Reactive": [],
    "Age Risk-First": risk_first("age_risk"),
    "Sensor Risk-First": risk_first("sensor_risk"),
    "Age Cost-Optimal": optimize("age_risk"),
    "Sensor Cost-Optimal": optimize("sensor_risk")
}

print("FROM PREDICTION TO DECISION")
print(f"Decision cycle: {DECISION_CYCLE}")
print(f"Eligible engines: {len(fleet)}")
print(f"Maintenance budget: ${BUDGET:,}")
print(f"Maximum interventions: {MAX_JOBS}")

with OUTPUT_FILE.open("w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "strategy",
        "selected_engines",
        "maintenance_spending",
        "evaluated_cost_proxy"
    ])

    for name, selection in strategies.items():
        selected = [a["id"] for a in selection]
        cost = evaluated_cost(selection)

        print(f"\nStrategy: {name}")
        print(f"Selected engines: {selected}")
        print(f"Maintenance spending: ${spending(selection):,.2f}")
        print(f"Evaluated cost proxy: ${cost:,.2f}")

        writer.writerow([
            name,
            selected,
            spending(selection),
            cost
        ])

print(f"\nResults exported to: {OUTPUT_FILE}")

# Experiment 05: Decision-Cycle Sensitivity Analysis

DECISION_CYCLES = range(80, 201, 20)

SENSITIVITY_FILE = DATA_DIR / "sensitivity_results.csv"

with SENSITIVITY_FILE.open("w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "decision_cycle",
        "eligible_engines",
        "observed_failures",
        "strategy",
        "maintenance_spending",
        "evaluated_cost_proxy"
    ])

    for cycle in DECISION_CYCLES:
        fleet = []

        for row in rows:
            if int(row["cycle"]) != cycle:
                continue

            engine = int(row["engine_id"])
            mc, fc = costs[engine]

            fleet.append({
                "id": engine,
                "age_risk": float(row["age_based_probability"]),
                "sensor_risk": float(row["sensor_based_probability"]),
                "actual": int(row["failure_within_30_cycles"]),
                "maintenance_cost": mc,
                "failure_cost": fc
            })

        if not fleet:
            continue

        strategies = {
            "Reactive": [],
            "Age Risk-First": risk_first("age_risk"),
            "Sensor Risk-First": risk_first("sensor_risk"),
            "Age Cost-Optimal": optimize("age_risk"),
            "Sensor Cost-Optimal": optimize("sensor_risk")
        }

        failures = sum(a["actual"] for a in fleet)

        print(f"\n--- Decision Cycle {cycle} ---")
        print(f"Eligible engines: {len(fleet)}")
        print(f"Observed failures: {failures}")

        for name, selection in strategies.items():
            cost = evaluated_cost(selection)

            print(f"{name}: ${cost:,.2f}")

            writer.writerow([
                cycle,
                len(fleet),
                failures,
                name,
                spending(selection),
                cost
            ])

print(f"\nSensitivity results saved to: {SENSITIVITY_FILE}")