# Market Readiness

## 1. Value proposition

**For** emergency triage nurses, ED managers and students of clinical informatics, **Clinical AI** gives an instant, consistent second opinion on triage acuity and the likely specialty, using only information collected at intake.

| Benefit | How |
|---|---|
| Consistency | Same inputs give the same estimate, reducing variability between staff |
| Speed | Result in about a second from vitals, history and symptoms |
| Early routing | Suggests the likely specialty so the right team can be alerted sooner |
| Transparency | Shows class probabilities, not just a label, plus an open validation page with confusion matrices |
| Safety by design | Intake-time features only; no diagnosis fields (limits target leakage) |

## 2. Competitor comparison

| | Manual ESI / Manchester | Commercial ML triage (e.g. KATE by Mednition) | Symptom-checker AI (e.g. Infermedica) | General LLMs | **Clinical AI (this project)** |
|---|---|---|---|---|---|
| Audience | Triage nurse | Hospital triage staff | Patients / call centres | Anyone | Students, demo, research |
| Output | Acuity level | ESI recommendation inside the EHR | Triage advice / urgency | Free text | Triage level + specialty with probabilities |
| Specialty routing | No | Limited | Partly | Unstructured | **Yes (11 specialties)** |
| EHR integration | n/a | Yes | Via API | No | **No** |
| Clinically validated | Yes (standard of care) | Published studies on real encounters | Published studies | Studies show variable calibration | **No (synthetic data)** |
| Cost | Staff time | Commercial licence | Commercial licence | Subscription | **Free, open source** |
| Explainability | Rule-based | Varies | Varies | Poor | Probabilities and public metrics |

Evidence base: a published evaluation of KATE reported it assigned ESI levels more accurately than nurses at its study sites, and a GPT-4 study found a tendency to overestimate severity. These show the market exists and that validation on real data is what separates products from prototypes.

**Our position:** a transparent, free learning and prototyping tool, not a replacement for validated commercial systems.

## 3. Business and sustainability ideas

- **Education:** a teaching sandbox for medical, nursing and data-science courses (institutional licences or free for students).
- **Research platform:** swap in real, de-identified hospital data to benchmark triage models; offer hosted evaluation reports.
- **Pilot as decision support:** after real validation and regulatory review, offer an EHR-integrated second-opinion service with subscription pricing per ED.
- **Open core:** keep the console and metrics open source; charge for hosting, integrations and support.
- **Sustainability:** low running cost (a single small server, no database); models are small and retrain in minutes; periodic retraining on new data keeps predictions current; audit logs and bias reports would be needed for clinical use.

## 4. Key Strengths & Development Opportunities

1. **Data-Driven AI Approach.** Built using a structured 30,000-record dataset inspired by NHAMCS 2022, providing a controlled and reproducible environment for model development and evaluation.

2. **AI-Powered Predictions.** Integrates Machine Learning models to support automated triage-level estimation and medical specialty prediction.

3. **Research & Development Ready.** Designed as a proof-of-concept platform that demonstrates the potential of AI in healthcare workflows, with opportunities for future clinical validation.

4. **Focused Clinical Inputs.** Uses structured patient information through a simplified input form, enabling efficient data collection and streamlined prediction workflows.

5. **Diagnosis-Based Specialty Classification.** Leverages diagnosis-related labels to demonstrate automated medical specialty classification and support future hospital-routing solutions.

6. **Future Fairness & Inclusivity.** Provides a foundation for future fairness assessments, demographic performance analysis, and more inclusive AI development.

7. **Scalable Architecture Potential.** Built as a lightweight demonstration platform with opportunities to introduce authentication, audit logging, EHR integration, and enterprise-level deployment.

8. **Continuous Improvement Potential.** Supports future model monitoring, performance tracking, dataset expansion, and periodic retraining to maintain model quality over time.

## 5. Roadmap to readiness

Validate on real de-identified data with clinician review, add fairness and calibration reports, build EHR (HL7/FHIR) integration, add authentication and audit logs, and complete the regulatory assessment for clinical decision-support software.
