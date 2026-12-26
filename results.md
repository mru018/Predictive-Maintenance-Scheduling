# Initial Computational Results
**Note:** Hypothetical demonstration using synthetic data; results are illustrative and do not represent validated real-world performance.

## Experiment 01 — Risk-Based versus Cost-Optimal Maintenance

### Experimental Setup

The initial experiment considers five hypothetical industrial assets with different failure probabilities, maintenance costs, and financial consequences of failure.

The model assumes:

- Maintenance budget: $2,000
- Maximum maintenance interventions: 2
- Assumed relative failure risk reduction after maintenance: 85%
- Optimization method: Exhaustive enumeration of feasible maintenance decisions

### Results

| Maintenance Strategy | Selected Assets | Maintenance Spending | Expected Total Cost |
|---|---|---:|---:|
| Reactive | None | $0 | $10,080.00 |
| Risk-first | A, D | $2,000 | $9,589.50 |
| Cost-optimal | B, C | $2,000 | $6,597.50 |

### Key Observations

- Cost-optimal maintenance reduced expected total cost by 34.55% compared with reactive maintenance.
- Cost-optimal maintenance reduced expected total cost by 31.20% compared with risk-first maintenance.
- Both risk-first and cost-optimal strategies operated under the same maintenance budget.

### Interpretation

The most interesting observation is that prioritizing equipment with the highest failure probability does not necessarily minimize operational costs.

The optimization model instead considers the interaction between failure probability, financial consequences, maintenance costs, and resource constraints.

This illustrates why predictive information alone may be insufficient for effective operational decision-making.

### Limitations

The current experiment uses hypothetical data, assumed maintenance effectiveness, and a single-period decision model. These results demonstrate the computational approach but do not establish real-world effectiveness or validate a machine learning model.

### Reproducibility

Run `python3 maintenance_demo.py` to reproduce the results.

### Next Research Step

Extend the model using equipment degradation data, estimated failure probabilities, and multi-period maintenance scheduling under uncertainty.
