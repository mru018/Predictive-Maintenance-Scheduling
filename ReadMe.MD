# From Prediction to Decision: Intelligent Maintenance Scheduling Under Uncertainty

## Research Motivation

Predicting equipment failure is only part of the challenge. The more consequential question is how to translate uncertain predictions into effective maintenance decisions when resources, time, and budgets are limited.

## Research Objective

This project aims to develop a Python-based decision-support framework integrating machine learning, stochastic modeling, and mathematical optimization for industrial maintenance scheduling.

## Central Research Question

Does improving failure prediction accuracy necessarily lead to better operational decisions, or can uncertainty-aware optimization deliver greater system reliability at a lower cost?

## Proposed Methodology

- Model equipment degradation and failure probability.
- Develop maintenance scheduling policies under resource and budget constraints.
- Compare reactive, preventive, prediction-based, and optimization-based maintenance strategies.
- Evaluate performance through computational experiments and sensitivity analysis.

## Performance Metrics

- Total maintenance cost
- Equipment downtime
- System reliability
- Resource utilization
- Robustness under uncertainty

## Research Status

This project is an early proof of concept. The repository includes a runnable demo that uses a simplified example to compare maintenance scheduling strategies under uncertainty. The preliminary results illustrate how the workflow connects equipment degradation and failure predictions to scheduling decisions under resource constraints.

## Author

Md Rakib Uddin

Research Interests: Operations Research, Industrial Engineering, Optimization, Machine Learning, and Industrial Systems Reliability.

## Repository Guide

- [Research Roadmap](RoadMap.MD) — Research direction, methodological development, and experimental objectives.
- [Python Implementation](maintenance_demo.py) — Initial computational model for constrained maintenance optimization.
- [Experimental Results](results.md) — Comparative results, interpretation, assumptions, and limitations.

## Running the Experiment

Download or clone this repository and execute:

    python3 maintenance_demo.py

The initial model uses the Python standard library and requires no additional packages.

## Preliminary Findings

Using the NASA C-MAPSS FD001 benchmark, incorporating sensor measurements reduced the logistic regression Brier score from 0.0992 to 0.0377, a reported reduction of 61.98% across 20 held-out engines.

However, improved predictive performance did not consistently translate into superior maintenance decisions. Sensor-informed cost optimization outperformed age-informed optimization in some decision scenarios but not in others.

This finding highlights the importance of evaluating predictive accuracy alongside economic consequences, uncertainty, and operational constraints.

The decision experiments use hypothetical cost and maintenance-effectiveness assumptions and should therefore be interpreted as preliminary computational evidence.

## Technical Report

[Read the Preliminary Technical Research Report](technical_report.md)
