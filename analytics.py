"""Dataset + model analytics for the Dashboard and Performance pages.

Everything here is derived from nhamcs_2022_ed_with_specialty_cleaned.csv (the
dataset the models were trained on by train_new_model.py) and from the
metrics JSON files written by that same script.
"""
from functools import lru_cache
from pathlib import Path
import json
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
CLEANED_CSV = BASE_DIR / "nhamcs_2022_ed_with_specialty_processed.csv"

TRIAGE_NAMES = {1: "Immediate", 2: "Emergent", 3: "Urgent", 4: "Semi-urgent", 5: "Nonurgent"}
TRIAGE_COLORS = {1: "#fb7185", 2: "#fb923c", 3: "#fbbf24", 4: "#38bdf8", 5: "#2dd4bf"}


def _metrics(name):
    path = BASE_DIR / name
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None


@lru_cache(maxsize=1)
def dataset_summary():
    """Aggregate statistics computed straight from the cleaned CSV."""
    if not CLEANED_CSV.exists():
        return None
    df = pd.read_csv(CLEANED_CSV, low_memory=False)
    total = len(df)

    triage = []
    for level, count in df["IMMEDR"].value_counts().sort_index().items():
        level = int(level)
        triage.append({
            "level": level, "name": TRIAGE_NAMES.get(level, str(level)),
            "color": TRIAGE_COLORS.get(level, "#94a3b8"),
            "count": int(count), "pct": count / total * 100,
        })
    # conic-gradient stops for the donut chart
    stops, acc = [], 0.0
    for t in triage:
        stops.append(f"{t['color']} {acc:.2f}% {acc + t['pct']:.2f}%")
        acc += t["pct"]

    spec_counts = df["primary_specialty"].value_counts()
    specialties = [{"name": n, "count": int(c), "pct": c / total * 100,
                    "bar": c / spec_counts.iloc[0] * 100}
                   for n, c in spec_counts.items()]

    vit = df.assign(TEMP=df["TEMPF"] / 10).groupby("IMMEDR")[
        ["AGE", "TEMP", "PULSE", "RESPR", "BPSYS", "POPCT", "PAINSCALE"]].mean()
    vitals = [{"name": TRIAGE_NAMES[int(l)], "level": int(l), "color": TRIAGE_COLORS[int(l)],
               **{k: float(v) for k, v in row.items()}} for l, row in vit.iterrows()]

    chronic_cols = {"HTN": "Hypertension", "DIABTYP2": "Type 2 diabetes", "ASTHMA": "Asthma",
                    "DEPRN": "Depression", "CAD": "Coronary artery disease",
                    "COPD": "COPD", "CHF": "Heart failure", "CANCER": "Cancer"}
    chronic = sorted(
        ({"name": label, "pct": float(df[col].mean() * 100)} for col, label in chronic_cols.items()),
        key=lambda x: x["pct"], reverse=True)

    return {
        "total": total, "columns": df.shape[1],
        "missing": int(df.isna().sum().sum()),
        "mean_age": float(df["AGE"].mean()), "median_age": float(df["AGE"].median()),
        "female_pct": float((df["SEX"] == 2).mean() * 100),
        "ems_pct": float((df["ARREMS"] == 1).mean() * 100),
        "injury_pct": float((df["INJURY"] > 0).mean() * 100),
        "high_acuity_pct": float(df["IMMEDR"].isin([1, 2]).mean() * 100),
        "triage": triage, "donut": ", ".join(stops),
        "specialties": specialties, "n_specialties": len(specialties),
        "vitals": vitals, "chronic": chronic,
    }


def _class_rows(report, order, names=None):
    rows = []
    for key in order:
        r = report.get(str(key))
        if r:
            rows.append({"name": (names or {}).get(key, str(key)), "precision": r["precision"],
                         "recall": r["recall"], "f1": r["f1-score"], "support": int(r["support"]),
                         "color": TRIAGE_COLORS.get(key) if names else None})
    return rows


def _matrix(m, labels):
    out = []
    for i, row in enumerate(m):
        total = sum(row) or 1
        out.append({"label": labels[i], "total": sum(row),
                    "cells": [{"n": v, "share": v / total, "diag": i == j} for j, v in enumerate(row)]})
    return out


def _model_block(metrics, names=None):
    if not metrics:
        return None
    labels = metrics["confusion_matrix_labels"]
    display = [(names or {}).get(l, str(l)) for l in labels]
    return {
        "task": metrics["task"], "target": metrics["target"],
        "accuracy": metrics["accuracy"], "macro_f1": metrics["macro_f1"],
        "weighted_f1": metrics["weighted_f1"], "rows_used": metrics["rows_used"],
        "train": metrics["training_rows"], "test": metrics["test_rows"],
        "classes": metrics["number_of_classes"], "note": metrics.get("note", ""),
        "per_class": _class_rows(metrics["classification_report"], labels, names),
        "labels": display, "matrix": _matrix(metrics["confusion_matrix"], display),
    }


def performance_data():
    triage = _model_block(_metrics("synthetic_triage_metrics.json"), TRIAGE_NAMES)
    specialty = _model_block(_metrics("synthetic_specialty_metrics.json"))
    if specialty:
        specialty["per_class"].sort(key=lambda r: r["f1"])
    return {"triage": triage, "specialty": specialty, "dataset": dataset_summary()}
