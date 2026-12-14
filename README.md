# Clinical AI — Emergency Department Triage & Specialty Routing

A Flask web app that estimates **triage immediacy** (5 levels) and the **most likely primary specialty** (11 classes) from information available at patient intake, using two scikit-learn models. It also includes an analytics dashboard and a model-validation page.

> **Educational project. Not a medical device.** The models are trained on a synthetic dataset modelled on NHAMCS 2022 and must not be used for real patient care. See [docs/MARKET_READINESS.md](docs/MARKET_READINESS.md#4-limitations).

**Live demo:** https://clinicalai-production.up.railway.app/ (free tier; the first load after idle can be slow)

## Features

| Page | Route | What it does |
|---|---|---|
| Triage console | `/` | Enter vitals, history and presenting symptoms; get triage level (Random Forest) and specialty (Extra Trees) with class probabilities |
| Dashboard | `/dashboard` | Dataset overview: triage and specialty distribution, vitals by triage level, patient mix |
| Model performance | `/performance` | Held-out accuracy, macro/weighted F1, per-class metrics and confusion matrices for both models |

## Screenshots

| Console | Dashboard | Performance |
|---|---|---|
| ![Console](docs/screenshots/console.png) | ![Dashboard](docs/screenshots/dashboard.png) | ![Performance](docs/screenshots/performance.png) |

## Results (held-out 10%, 3,000 rows)

| Model | Algorithm | Accuracy | Macro F1 |
|---|---|---|---|
| Triage immediacy (5 classes) | Random Forest | 86.5% | 0.845 |
| Primary specialty (11 classes) | Extra Trees | 97.8% | 0.976 |

The very high scores reflect the synthetic data, so expect lower numbers on real records.

## Installation

Requirements: Python 3.10+ and Git.

```bash
git clone https://github.com/mahmoud1q2-hub/clinicalai.git
cd clinicalai
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS / Linux
pip install -r requirements.txt
```

### Model files

The trained models are too large for GitHub and are not in the repo:

- `synthetic_triage_model.joblib` (~117 MB)
- `specialty_model.joblib` (~76 MB)

Either download them from the Hugging Face repo `spiderx107/clinicalai-models` (`python download_models.py` after setting `MODELS_BASE_URL=https://huggingface.co/spiderx107/clinicalai-models/resolve/main`), or retrain them:

```bash
python train_new_model.py
```

> `train_new_model.py` writes `synthetic_triage_model.joblib` and `synthetic_specialty_model.joblib`, but `app.py` loads `specialty_model.joblib`. After retraining, rename the specialty file: `mv synthetic_specialty_model.joblib specialty_model.joblib` (Windows: `ren`).

> The models were saved with scikit-learn 1.9.0 (pinned in `requirements.txt`). Use the same version to avoid unpickling warnings.

## Running

```bash
python app.py
```

Open http://127.0.0.1:5001. Production command:

```bash
gunicorn app:app --workers 1 --threads 2 --timeout 120 --bind 0.0.0.0:$PORT
```

## Project structure

```
app.py                  Flask routes, form validation, prediction
analytics.py            Dashboard and performance data (from the CSV + metrics JSON)
rfv_search.py           Symptom (reason-for-visit) search
rfv_codes.json          NHAMCS reason-for-visit code list
train_new_model.py      Trains both models and writes metrics JSON and plots
download_models.py      Fetches model files at deploy time
requirements.txt        Python dependencies (scikit-learn pinned)
Dockerfile              Container image (gunicorn on port 7860)
nhamcs_2022_ed_with_specialty.csv             Raw NHAMCS 2022 extract (16,025 rows)
nhamcs_2022_ed_with_specialty_processed.csv   Training data used by the models (30,000 rows, 31 columns)
synthetic_*_metrics.json                      Metrics shown on /performance
*_confusion_matrix.png, *_class_counts.png    Plots written by the training script
templates/              Jinja templates (console, dashboard, performance, base layout)
static/                 Symptom search and console JavaScript
docs/                   Architecture, user guide, API, market readiness, screenshots
```

## Documentation

- [Architecture](docs/ARCHITECTURE.md)
- [User guide](docs/USER_GUIDE.md)
- [API reference](docs/API.md)
- [Market readiness](docs/MARKET_READINESS.md) (value proposition, competitors, sustainability, limitations)

## Team

| Name | GitHub | Role |
|---|---|---|
| Mahmoud Ashraf | @mahmoud1q2-hub | Backend (team leader) |
| Mohamed Magdy | _@username_ | Data science |
| Mostafa Mohamed | _@username_ | Front end |
| Mostafa Mahmoud | _@username_ | AI and data science |
| Moaz Yasser | _@username_ | Backend |

### Contribution workflow

1. `git pull origin main` before starting.
2. Work on a branch: `git checkout -b feature/short-name`.
3. Small, descriptive commits (`git commit -m "Add confusion matrix heatmap"`).
4. Push and open a Pull Request; a teammate reviews and merges.

## License

Educational use. Add a license file if you plan to share the code publicly.
