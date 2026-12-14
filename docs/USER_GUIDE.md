# User Guide

## 1. Triage console (`/`)

1. **Patient & vital signs**: enter age, sex, temperature (°F), pulse, respiratory rate, systolic and diastolic blood pressure, oxygen saturation and pain scale (0–10). Set the history flags (asthma, cancer, cerebrovascular disease).
2. **Presentation & history**: choose the EMS arrival code, episode code and injury code. In *Reason for visit symptoms* click a field and type to search (for example "chest pain"), then pick a symptom. RFV1 is the main complaint; RFV2 and RFV3 are optional.
3. Click **Run machine learning analysis**.
4. Read the results:
   - **Predicted triage immediacy**: level 1 (Immediate) to 5 (Nonurgent) with the model score and a probability bar for each level.
   - **Primary specialty prediction**: the most likely specialty with ranked alternatives.

If a value is out of range the form shows an error message and no prediction is made.

The models also use some features the form does not ask for (such as hypertension, race/ethnicity and payer). These are filled with typical values, so results are approximate.

### Example

| Input | Value |
|---|---|
| Age / Sex | 70 / Male |
| Pulse / Resp / SpO₂ | 130 / 28 / 88 |
| Systolic BP / Pain | 90 / 9 |
| Symptom (RFV1) | Chest pain |

Expected behaviour: a high-acuity triage level and a cardiology or pulmonology specialty. A patient with normal vitals and a minor complaint should return a low-acuity level.

## 2. Dashboard (`/dashboard`)

Summary of the training data: total records, high-acuity share, top specialty, triage level distribution, specialty distribution, average vitals per triage level, and patient mix (EMS arrivals, injuries, chronic conditions).

## 3. Model performance (`/performance`)

For each model: accuracy, macro F1, weighted F1, per-class precision/recall/F1 and a confusion matrix. Darker cells mean a larger share of that true class. Triage errors mostly fall between neighbouring levels.

## Navigation

On large screens use the left sidebar; on phones and tablets use the tab strip at the top of each page.

## Important

Outputs are estimates from a model trained on synthetic data. They are for learning and demonstration only and must not guide real clinical decisions.
