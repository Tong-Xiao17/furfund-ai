"""Long-stay risk validation on the Kaggle-hosted historical PetFinder.my data.

Source (round 3, 2026-12-25): the PetFinder.my - AI Fur Good competition
mounts its starter datasets on Kaggle, including
``petfinder-adoption-prediction/train/train.csv`` (14,993 labelled profiles
from the earlier PetFinder.my Adoption Prediction Kaggle competition).
Competition rules B.6 explicitly permit "historical PetFinder.my datasets
hosted on Kaggle"; scraping the live site is prohibited and is not done.

This replaces the earlier TensorFlow-hosted petfinder-mini extract, whose
provenance did not match the rules wording. The data file itself is read
from the Kaggle mount at run time and is never redistributed in this repo.

Target: AdoptionSpeed >= 3 (adopted after 30 days, or not adopted).
Model: ensemble of L2 logistic regression + histogram gradient boosting
(same code family as ml/real_data_validation.py), 5-fold CV, out-of-fold
metrics, prevalence + rule baselines, subgroup error analysis.
Honest scope: this validates long-stay targeting for fundraising. It does
not validate donor conversion, which needs pilot first-party A/B data.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from real_data_validation import auc, cv_evaluate, metrics, one_hot  # noqa: E402


def find_train_csv(explicit: str | None = None) -> Path:
    if explicit:
        return Path(explicit)
    hits = sorted(Path("/kaggle/input").rglob("train.csv"))
    hits = [h for h in hits if "petfinder-adoption-prediction" in str(h)] or hits
    for h in hits:
        cols = pd.read_csv(h, nrows=0).columns
        if "AdoptionSpeed" in cols and "PhotoAmt" in cols:
            return h
    raise FileNotFoundError(
        "Kaggle PetFinder.my train.csv not found under /kaggle/input; "
        "attach the petfinder-ai-fur-good competition data source.")


def _black_color_id(train_csv: Path) -> int:
    for cand in train_csv.parent.rglob("color_labels.csv"):
        labels = pd.read_csv(cand)
        row = labels[labels["ColorName"].astype(str).str.lower() == "black"]
        if len(row):
            return int(row.iloc[0]["ColorID"])
    return 1  # documented Kaggle color code: 1 = Black


def kaggle_longstay(train_csv: Path) -> dict:
    df = pd.read_csv(train_csv)
    y = (df["AdoptionSpeed"] >= 3).astype(int).values
    desc = df["Description"].fillna("")
    black = _black_color_id(train_csv)
    feats = {
        "age_months_log": np.log1p(df["Age"].values.astype(float)),
        "fee_log": np.log1p(df["Fee"].values.astype(float)),
        "photo_amt": df["PhotoAmt"].values.astype(float),
        "video_amt": df.get("VideoAmt", pd.Series(0, index=df.index)).values.astype(float),
        "desc_words_log": np.log1p(desc.str.split().str.len().fillna(0).values),
        "desc_has_exclaim": desc.str.contains("!").astype(float).values,
        "is_dog": (df["Type"] == 1).astype(float).values,
        "is_male": (df["Gender"] == 1).astype(float).values,
        "vaccinated_yes": (df["Vaccinated"] == 1).astype(float).values,
        "sterilized_yes": (df["Sterilized"] == 1).astype(float).values,
        "healthy": (df["Health"] == 1).astype(float).values,
        "size_large": (df["MaturitySize"] >= 3).astype(float).values,
        "fur_long": (df["FurLength"] == 3).astype(float).values,
        "color_black": (df["Color1"] == black).astype(float).values,
        "quantity_log": np.log1p(df.get("Quantity", pd.Series(1, index=df.index)).values.astype(float)),
        "age_x_dog": np.log1p(df["Age"].values.astype(float)) * (df["Type"] == 1).values,
        "photo_x_desc": df["PhotoAmt"].values * np.log1p(desc.str.split().str.len().fillna(0).values) / 10,
    }
    X = np.column_stack(list(feats.values()))
    names = list(feats.keys())
    for col in ["Breed1", "Color1"]:
        oh, oh_names = one_hot(df[col].fillna(0).astype(str), top=10)
        X = np.column_stack([X, oh])
        names += oh_names
    oof, fold_aucs = cv_evaluate(X, y)
    rule = np.log1p(df["Age"].values.astype(float)) - 0.5 * df["PhotoAmt"].values
    sub = {}
    for label, mask in [("dog", df["Type"] == 1), ("cat", df["Type"] == 2),
                        ("senior_age>60m", df["Age"] > 60),
                        ("young_age<=6m", df["Age"] <= 6),
                        ("black_coat", df["Color1"] == black),
                        ("fee_free", df["Fee"] == 0)]:
        m = np.asarray(mask)
        if y[m].sum() > 20 and y[m].sum() < m.sum() - 20:
            sub[label] = {"n": int(m.sum()),
                          "positive_rate": round(float(y[m].mean()), 4),
                          "auc": round(auc(y[m], oof[m]), 4)}
    return {
        "dataset": "PetFinder.my Adoption Prediction train.csv, Kaggle-hosted "
                   "starter data of the AI Fur Good competition "
                   "(historical dataset; rules B.6 permit Kaggle-hosted "
                   "historical PetFinder.my datasets)",
        "source_path": str(train_csv),
        "source_sha256": hashlib.sha256(train_csv.read_bytes()).hexdigest(),
        "n": int(len(df)),
        "target": "AdoptionSpeed>=3 (adopted after 30d or never)",
        "cv_fold_aucs": [round(a, 4) for a in fold_aucs],
        "model_oof": metrics(y, oof),
        "component_aucs": cv_evaluate.last,
        "baseline_prevalence_log_loss": round(
            float(-np.mean(y * np.log(y.mean()) + (1 - y) * np.log(1 - y.mean()))), 4),
        "rule_baseline_auc": round(auc(y, rule), 4),
        "subgroups": sub,
        "features": names,
    }


if __name__ == "__main__":
    path = find_train_csv(sys.argv[1] if len(sys.argv) > 1 else None)
    print(json.dumps(kaggle_longstay(path), indent=2, ensure_ascii=False))
