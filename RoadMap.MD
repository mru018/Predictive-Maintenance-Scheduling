# Research Roadmap

## 1. Starting Point

My interest in this problem comes from a fundamental observation: a model that predicts equipment failure more accurately may not necessarily lead to better maintenance decisions.

I want to investigate this distinction by connecting predictive modeling with optimization under realistic operational constraints.

## 2. Problem Formulation

- Represent equipment degradation and failure uncertainty mathematically.
- Define maintenance decisions, cost functions, and resource constraints.
- Establish a baseline maintenance scheduling model.

## 3. Predictive Modeling

- Identify and analyze a suitable equipment degradation dataset. c-mapss fd001
- Develop models for estimating failure probabilities.
- Initial baseline evaluation: The age-based failure probability model achieved a Brier score of 0.0870, compared with 0.1331 for the constant baseline, representing a 34.6% reduction in prediction error across 20 held-out engines over a 30-cycle prediction horizon.
- Sensor-based model evaluation: Incorporating sensor measurements alongside equipment age reduced the logistic regression Brier score from 0.0992 to 0.0377, an approximately 61.98% improvement on the same 20 held-out engines. This preliminary finding suggests that sensor information provides predictive value beyond equipment age alone.
- Examine prediction errors, probability calibration, and uncertainty.
- Validate performance on previously unseen equipment data.

## 4. From Prediction to Optimization

- Translate estimated failure probabilities into maintenance decisions.
- Develop deterministic and stochastic optimization models.
- Incorporate limited maintenance budgets, workforce availability, and equipment downtime.
- Preliminary decision experiments: Sensor-informed cost optimization reduced the evaluated cost proxy relative to reactive maintenance at decision cycles 120 and 140, while no-failure windows revealed the economic consequences of unnecessary intervention. These findings illustrate the importance of integrating predictive information with operational constraints and are conditional on hypothetical cost and maintenance-effectiveness assumptions.

## 5. Experimental Investigation

Compare four maintenance strategies:

- Reactive maintenance
- Periodic preventive maintenance
- Prediction-based maintenance
- Uncertainty-aware optimization

Investigate whether improvements in predictive accuracy translate into measurable reductions in operational cost and downtime under identical experimental conditions.

## 6. Sensitivity and Robustness Analysis

Examine how maintenance decisions change when:

- Prediction uncertainty increases.
- Maintenance resources become limited.
- Equipment degradation patterns vary.
- Failure and downtime costs change.

## 7. Research Documentation

- Maintain reproducible Python implementations.
- Record modeling assumptions and experimental configurations.
- Document unexpected findings, unsuccessful experiments, and limitations.
- Prepare a technical report supported by validated results.

## Research Status

Currently under development. The methodology will evolve based on experimental evidence rather than predetermined conclusions.

