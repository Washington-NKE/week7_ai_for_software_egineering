## Part 1 — Theoretical Understanding

### 1. Short Answer Questions

#### Q1 — Define Algorithmic Bias and provide two examples

Definition
- Algorithmic bias occurs when an AI system produces systematic, repeatable errors that result in unfair outcomes, often privileging one group over another. Common causes include unrepresentative training data or flawed model assumptions.

Examples
- Healthcare: A risk-prediction model used U.S. healthcare costs as a proxy for medical need. Because marginalized groups historically had less access to care (and lower costs), the model under‑estimated their needs and favored white patients.
- Language Models: LLMs can perpetuate gender stereotypes (e.g., completing "The doctor asked the nurse..." with gendered roles), reflecting biased associations in training data.

#### Q2 — Transparency vs Explainability

- Transparency (the "What"): Disclosure that an AI system is used, who owns it, and what data and inputs are involved.
- Explainability (the "Why"): The ability to describe, in human-understandable terms, how the AI reached a specific decision.
- Importance: Transparency enables accountability; explainability enables due process and the ability to challenge decisions (e.g., loan denials).

#### Q3 — GDPR Impact on AI

- Article 22 (Right to Explanation): Limits fully automated decisions with legal effects and requires options for human intervention and explanations.
- Data Minimization: Collect only data strictly necessary for the task; avoid hoarding data for undefined future uses.
- Consent: Require explicit consent for processing sensitive personal data for AI training.

---

### 2. Ethical Principles Matching

- Ensuring AI does not harm individuals or society: B) Non-maleficence  
- Respecting users’ right to control their data and decisions: C) Autonomy  
- Designing AI to be environmentally friendly: D) Sustainability  
- Fair distribution of AI benefits and risks: A) Justice

---

## Part 2 — Case Study Analysis

### Case 1 — Biased Hiring Tool (Amazon)

Source of Bias
- Training Data: Resumes over a 10-year period reflected a male-dominated industry, biasing the model.
- Proxy Variables: Even with explicit gender removed, the model learned proxies (linguistic patterns, activities) correlated with gender.

Remediation Strategies
- Resampling / Re-weighting: Oversample underrepresented groups or apply sample weights to balance training data.
- Adversarial Debiasing: Train an adversary that penalizes the model when it encodes protected attributes (e.g., gender).
- Counterfactual Testing: Verify invariance by changing protected attributes (e.g., swap gender indicators) while keeping qualifications identical.

Fairness Metrics to Use
- Disparate Impact Ratio: Selection rate of unprivileged vs privileged group (target > 0.8).
- Equal Opportunity Difference: Ensure True Positive Rates are similar across groups.

---

### Case 2 — Facial Recognition in Policing

Ethical Risks
- Wrongful Arrests: Misidentification of minorities due to non-diverse training datasets (real-world harms).
- Violation of Due Process: Proprietary systems can prevent defendants from examining evidence generation.
- Chilling Effect: Mass surveillance can suppress free speech and assembly.

Responsible Deployment Policies
- Human-in-the-Loop (HITL): Matches must be treated as investigative leads requiring human verification — never sole grounds for arrest.
- High Confidence Thresholds: Only flag matches above a very high confidence (e.g., ≥ 99%) for follow-up.
- Ban on Real-Time Surveillance: Restrict use to targeted, post-event forensic analysis; avoid real-time crowd scanning.

---

## Washington Mwangi