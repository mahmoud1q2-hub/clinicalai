# Architecture

## Overview

```
Browser ──► Flask (app.py) ──► joblib models (Random Forest, Extra Trees)
               │
               ├─► rfv_search.py + rfv_codes.json   (symptom → NHAMCS code)
               └─► analytics.py ──► cleaned CSV + metrics JSON (dashboard, performance)
```

A single Flask process serves server-rendered Jinja pages. There is no database: data comes from files in the repo, and models are loaded once at start-up.

## Components

| Component | File | Responsibility |
|---|---|---|
| Web app | `app.py` | Routes, input validation (`parse_form`), building the model row, prediction and ranking of class probabilities |
| Analytics | `analytics.py` | Aggregates the cleaned CSV and reshapes metrics JSON for the templates |
| Symptom search | `rfv_search.py` | Fuzzy search over reason-for-visit codes; used by `/api/rfv` |
| Training | `train_new_model.py` | Preprocessing, training, evaluation; writes models and metrics |
| Deploy helper | `download_models.py` | Downloads the large `.joblib` files at build time |
| Views | `templates/` | `base_app.html` shared layout; `index.html` (console), `dashboard.html`, `performance.html` |
| Front-end | `static/` | Symptom type-ahead and console behaviour; Tailwind via CDN |

## Machine-learning pipeline

1. **Data**: `nhamcs_2022_ed_with_specialty_processed.csv`, 30,000 rows and 31 columns, synthetic and modelled on the 16,025-record NHAMCS 2022 extract (`nhamcs_2022_ed_with_specialty.csv`).
2. **Features** (intake-time only, 23 in `train_new_model.py`; diagnosis and post-intake outcomes are excluded to limit target leakage):

   | Source | Features |
   |---|---|
   | Entered in the console form (14) | `AGE`, `TEMPF`, `PULSE`, `RESPR`, `BPSYS`, `BPDIAS`, `POPCT`, `PAINSCALE`, `ASTHMA`, `CANCER`, `SEX`, `ARREMS`, `INJURY`, `RFV1` |
   | Not in the form, imputed (9) | `HTN`, `DIABTYP2`, `COPD`, `CHF`, `CAD`, `DEPRN`, `TOTCHRON`, `RACERETH`, `PAYTYPER` |
   | In the form but not used by the models | `CEBVD`, `EPISODE`, `RFV2`, `RFV3` |

   The app reads the feature list stored inside each `.joblib` bundle, so form fields the model does not use are validated and ignored.
3. **Preprocessing**: median imputation for numeric columns; most-frequent imputation and one-hot encoding for categorical columns.
4. **Models**: Random Forest (180 trees) for triage immediacy (`IMMEDR`, 1–5); Extra Trees (180 trees) for `primary_specialty` (11 classes).
5. **Evaluation**: 90/10 split, accuracy, macro and weighted F1, per-class report, confusion matrix. Results are stored in `synthetic_*_metrics.json` and rendered by `/performance`.

## Request flow (prediction)

1. Browser `POST /` with the intake form.
2. `parse_form` validates ranges and categories and returns errors if any.
3. `make_model_row` aligns the values to each model's feature list; missing features are imputed by the pipeline.
4. `predict` returns the top class and the ranked probabilities.
5. The template renders the triage level, specialty and probability bars.

## Deployment

Hosted on Railway (free tier) from the `main` branch. Build: `pip install -r requirements.txt && python download_models.py`. Start: gunicorn with one worker to stay under the 0.5 GB RAM limit. Models are loaded once and memory-mapped to reduce RAM.

## Design decisions

- **Server-side rendering** keeps the app simple and dependency-light.
- **Models served in-process** avoids a separate inference service; acceptable at demo scale.
- **Models stored outside Git** because of GitHub's 100 MB file limit.
