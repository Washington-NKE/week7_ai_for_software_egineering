# Guideline for Ethical AI Use in Healthcare

A concise, practical guideline to ensure AI deployments improve patient outcomes without compromising safety, privacy, or equity.

---

## 1. Objective
Ensure AI tools enhance care while preserving patient safety, autonomy, and fairness across all patient groups.

---

## 2. Patient Consent Protocols
- Informed consent: Patients must be told when AI contributes to diagnosis or treatment.
- Distinct consents:
  - Clinical use (immediate care) — required for AI-assisted decisions.
  - Research / training use — separate, explicit consent.
- Opt-out: Patients may refuse AI-assisted analysis if clinically safe; document opt-out in the medical record.
- Audit trail: Record consent decisions and timestamps in the EMR.

Example consent snippet:
- "An AI system will assist your clinician in evaluating [condition]. You may opt out of AI-assisted analysis. Do you consent to AI-assisted care? [Yes] [No]"

---

## 3. Bias Mitigation Strategies
- Model Card requirement: Vendors must supply a model card describing training data demographics, known limitations, and performance metrics.
- Representative data: Verify training/validation datasets include local patient demographics (age ranges, ethnicities, common comorbidities).
- Subgroup audits: Run pre-deployment tests on vulnerable subgroups; report error rates and confidence intervals.
- Continuous monitoring: Post-deployment fairness checks (monthly or after major retrain) with alerts for metric degradation.

Key checks:
- Disparate error rates (FP / FN) by subgroup
- Calibration by subgroup
- Data drift detection

---

## 4. Transparency & Accountability
- Physician-in-the-loop: A qualified clinician must review and sign off on all high‑stakes AI outputs (e.g., diagnoses, prescriptions, triage escalation).
- Explainability: Provide human‑readable explanations for high‑impact predictions (feature importance, saliency maps where appropriate).
- Incident reporting: Log AI-related near‑misses and errors in a central ethics registry for root‑cause analysis.

Incident log fields (minimum):
- Case ID | Date/Time | AI tool & version | Outcome | Clinician actions | Root cause (if known) | Follow-up

---

## 5. Implementation Checklist
- [ ] Require vendor model cards before procurement.
- [ ] Integrate consent capture into admission/consult workflows.
- [ ] Implement subgroup performance tests in CI for model releases.
- [ ] Enable clinician override and explicit sign-off for high‑risk recommendations.
- [ ] Create an AI incident registry and review cadence (weekly/biweekly).
- [ ] Schedule periodic revalidation and fairness audits (quarterly or on data shifts).

---

## 6. Governance & Monitoring
- Assign an AI clinical safety officer responsible for approvals, audits, and incident response.
- Define SLAs with vendors for model updates and vulnerability disclosures.
- Maintain versioned model cards, validation reports, and audit logs accessible to governance teams.

---

## 7. Quick Templates
Consent line:
- "I acknowledge that AI-assisted tools may inform my care. I consent to AI-assisted clinical decision support: [Signed / Date]"

Incident report header:
- "AI Incident — Tool: [name] | Version: [v] | Date: [YYYY-MM-DD] | Reporter: [clinician]"

--- 

Keep records concise, test for equity, and require clinician oversight for all high‑stakes AI use.