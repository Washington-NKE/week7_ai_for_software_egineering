# Audit Report — Racial Bias in Recidivism Prediction (COMPAS)

## Executive summary
An audit of the COMPAS model using IBM AI Fairness 360 shows systematic racial disparities: African‑American defendants experience much higher False Positive Rates (FPR) than Caucasian defendants and the Disparate Impact score is well below the 0.8 threshold, indicating unfair outcomes for the unprivileged group.

## Key findings
- False Positive Rate (FPR): African‑American defendants are roughly twice as likely to be falsely classified as "high risk" compared with Caucasian defendants across many runs.
- Disparate Impact: Typically around 0.6 or lower (below the 0.8 "80% rule" benchmark).
- Net effect: The model disproportionately penalizes African‑American defendants, increasing the risk of wrongful high‑risk labels.

## Metrics & visualizations
Metrics analyzed
- False Positive Rate (FPR) by race
- Disparate Impact (selection rate ratio)
- Equalized odds / True Positive Rate parity (checked as supplementary)
- Calibration (checked qualitatively)

Visualizations (recommended)
- Bar chart: FPR by race
- Histogram / density: risk score distributions by race
- Calibration plot: predicted risk vs observed recidivism by race

## Root causes
- Historical/systemic bias in policing and arrests: "Prior arrests" is a strong predictive feature; over‑policing in minority communities inflates these priors.
- Label bias: Arrests and charges in the data reflect enforcement patterns, not objective criminal propensity.
- Feature and sampling imbalance: Training data mirrors historical disparities and underrepresents mitigating context.

## Remediation steps (applied / recommended)
Pre-processing
- Reweighing: Assign higher weights to favorable outcomes for the unprivileged group during training so the model learns to treat similar outcomes more equitably.

In-processing
- Adversarial debiasing: Train a predictor with an adversary attempting to infer race from predictions; optimize so predictions remain accurate while minimizing race information leakage.

Post-processing
- Calibrated Equality of Odds (post-processing adjustment): Tune decision thresholds or apply calibrated adjustments for the unprivileged group to equalize FPR (and/or TPR) while preserving calibration as much as possible.

## Recommended evaluation procedure
1. Apply each remediation technique independently and in combination.
2. Recompute FPR, TPR, Disparate Impact, and calibration curves.
3. Perform cross‑validation and bootstrap sampling to assess stability of fairness gains.
4. Conduct counterfactual tests (swap protected attribute values while holding other features constant) to validate invariance.
5. Document performance tradeoffs (accuracy vs fairness) and thresholds chosen.

## Operational recommendations
- Human review: Model outputs should be investigative leads, not sole grounds for decisions (human‑in‑the‑loop).
- Monitoring: Continuous post‑deployment monitoring of fairness metrics and data shifts.
- Transparency & documentation: Release model card, data provenance, and audit logs where legally and ethically permissible.
- Policy: Restrict high‑stakes automated use without robust human oversight and appeal mechanisms.

## Appendix
- Toolkit used: IBM AI Fairness 360 for metric calculation and remediation algorithms.
- Data notes: COMPAS dataset; key feature of concern — prior arrests/prior convictions.

<!-- End of report -->