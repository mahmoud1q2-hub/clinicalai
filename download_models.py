"""Download the large model files at build time (they are too big for GitHub)."""
import os, urllib.request
from pathlib import Path

BASE = os.environ["MODELS_BASE_URL"].rstrip("/")   # e.g. https://huggingface.co/USER/clinicalai-models/resolve/main
FILES = ["synthetic_triage_model.joblib", "specialty_model.joblib"]

for name in FILES:
    target = Path(__file__).resolve().parent / name
    if target.exists():
        print("exists:", name); continue
    print("downloading", name, flush=True)
    urllib.request.urlretrieve(f"{BASE}/{name}", target)
    print("done:", name, round(target.stat().st_size / 1e6), "MB", flush=True)
