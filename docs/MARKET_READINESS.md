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

## 4. Limitations

1. **Synthetic training data.** The 30,000-row dataset is modelled on NHAMCS 2022 and is not real patient data. Scores such as 86.5% and 97.8% are not expected to hold in practice.
2. **No clinical validation.** The system has not been tested prospectively, reviewed by clinicians or approved by any regulator.
3. **Not a medical device.** It must not be used for real triage or treatment decisions.
4. **Limited inputs.** Free-text notes, imaging, labs and prior history are not used; chronic conditions other than asthma and cancer, race/ethnicity and payer are not collected by the form and are filled with typical values.
5. **Label definitions.** The specialty is derived from the dataset's diagnosis-based label, which may not match how a hospital routes patients.
6. **Fairness not assessed.** Performance across age, sex and race/ethnicity groups has not been audited.
7. **Scale.** Single-process demo hosting; no authentication, audit trail or EHR integration; free hosting sleeps when idle.
8. **Model drift.** No monitoring or retraining pipeline.

## 5. Roadmap to readiness

Validate on real de-identified data with clinician review, add fairness and calibration reports, build EHR (HL7/FHIR) integration, add authentication and audit logs, and complete the regulatory assessment for clinical decision-support software.
