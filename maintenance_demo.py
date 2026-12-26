"""
Predictive Maintenance Scheduling Under Uncertainty
Initial computational demonstration.

This example uses hypothetical equipment data to
investigate the difference between risk-based
maintenance and cost-optimal maintenance decisions.
"""

from dataclasses import dataclass
from itertools import combinations


@dataclass(frozen=True)
class Asset:
    name: str
    failure_probability: float
    maintenance_cost: int
    failure_cost: int


# Illustrative equipment data (not experimental data)
assets = [
    Asset("A", 0.65, 1400, 2200),
    Asset("B", 0.50, 1200, 8000),
    Asset("C", 0.35, 800, 7000),
    Asset("D", 0.30, 600, 5000),
    Asset("E", 0.20, 500, 3500),
]

BUDGET = 2000
MAX_JOBS = 2
RESIDUAL_RISK = 0.15


def spending(selection):
    return sum(a.maintenance_cost for a in selection)


def feasible(selection):
    return (
        len(selection) <= MAX_JOBS
        and spending(selection) <= BUDGET
    )


def expected_cost(selection):
    return spending(selection) + sum(
        a.failure_probability
        * a.failure_cost
        * (RESIDUAL_RISK if a in selection else 1)
        for a in assets
    )


# Strategy 1: Reactive maintenance
reactive = []


# Strategy 2: Prioritize highest failure probability
def risk_first():
    selected = []

    for a in sorted(
        assets,
        key=lambda a: a.failure_probability,
        reverse=True
    ):
        if feasible(selected + [a]):
            selected.append(a)

    return selected


# Strategy 3: Constrained cost optimization
candidates = [
    c
    for n in range(MAX_JOBS + 1)
    for c in combinations(assets, n)
    if feasible(c)
]

optimal = min(candidates, key=expected_cost)


# Comparative analysis
print("Hypothetical demonstration")
for label, selected in [
    ("Reactive", reactive),
    ("Risk-first", risk_first()),
    ("Cost-optimal", optimal),
]:
    print(f"\nStrategy: {label}")
    print("Selected assets:", [a.name for a in selected])
    print(f"Maintenance spending: ${spending(selected):,.2f}")
    print(f"Expected total cost: ${expected_cost(selected):,.2f}")


# Verify optimization performance
assert expected_cost(optimal) <= expected_cost(risk_first())
