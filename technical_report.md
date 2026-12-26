# From Prediction to Decision: Evaluating Failure Probabilities for Constrained Maintenance Optimization

**Author:** Md Rakib Uddin  
**December 2026 | Preliminary Technical Research Report**

## 1. Research Motivation

Predictive maintenance is frequently evaluated through the accuracy of failure predictions. However, operational performance depends on how those predictions are translated into decisions under resource constraints.

This study investigates whether improved predictive information can support more economically effective maintenance decisions.

## 2. Data and Methodology

The NASA C-MAPSS FD001 simulated turbofan degradation dataset contains 20,631 observations from 100 engines.

The study uses 80 engines for training and 20 held-out engines for evaluation. Failure probabilities are estimated over a 30-cycle prediction horizon.

The predictive models are subsequently connected to a constrained maintenance optimization framework that considers maintenance expenditure, failure consequences, and intervention capacity.

## 3. Predictive Modeling Results

| Model | Brier Score |
|---|---:|
| Constant baseline | 0.1331 |
| Empirical age-based model | 0.0870 |
| Age-only logistic regression | 0.0992 |
| Age-and-sensor logistic regression | 0.0377 |

Incorporating sensor measurements reduced the logistic regression Brier score by 61.98%, based on the computational output, suggesting that equipment condition provides substantial predictive information beyond operating age alone.

## 4. Decision Optimization

Five maintenance strategies were evaluated:

- Reactive maintenance
- Age-based risk prioritization
- Sensor-based risk prioritization
- Age-informed cost optimization
- Sensor-informed cost optimization

The experiments considered a $3,000 hypothetical maintenance budget, a maximum of three interventions, and an assumed maintenance effectiveness of 85%.

Sensitivity analysis covered seven decision cycles between 80 and 200.

## 5. Preliminary Findings

Sensor-informed cost optimization reduced the evaluated cost proxy relative to reactive maintenance at decision cycles 120 and 140.

Conversely, no-failure windows demonstrated the economic consequences of unnecessary intervention.

These observations emphasize that predictive quality and decision quality must be evaluated separately. Further analysis is needed to establish whether improved prediction consistently outperforms age-based decision policies.

## 6. Limitations and Future Work

The current framework uses simulated degradation data, hypothetical economic parameters, and separate single-period decision scenarios. It does not establish real-world maintenance effectiveness.

Future research will examine external validation, probability calibration, multi-period scheduling, and robustness under varying operational constraints.

## 7. Reproducibility

The repository contains Python implementations, predictive model evaluations, and decision sensitivity results. AI assistance was used in code and documentation drafting, with computational experiments executed locally.

Dataset source:
https://data.nasa.gov/dataset/cmapss-jet-engine-simulated-data