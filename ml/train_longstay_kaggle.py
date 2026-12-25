"""Train + export the product long-stay model on Kaggle (round 3).

Run as a private Kaggle kernel with the petfinder-ai-fur-good competition
data source attached. Reads the Kaggle-hosted historical PetFinder.my
train.csv from /kaggle/input (never redistributed), trains the exact
17-feature L2 logistic regression that ml/longstay.py serves, reports
5-fold CV out-of-fold metrics for that product feature set, refits on all
rows, and prints EXPORT_JSON with weights/mu/sd for ml/longstay_model.json.
"""
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd

FEATURES = [
    "age_months_log", "fee_log", "photo_amt", "video_amt", "desc_words_log",
    "desc_has_exclaim", "is_dog", "is_male", "vaccinated_yes",
    "sterilized_yes", "healthy", "size_large", "fur_long", "color_black",
    "quantity_log", "age_x_dog", "photo_x_desc",
]


def find_train_csv():
    hits = sorted(Path("/kaggle/input").rglob("train.csv"))
    hits = [h for h in hits if "petfinder-adoption-prediction" in str(h)] or hits
    for h in hits:
        cols = pd.read_csv(h, nrows=0).columns
        if "AdoptionSpeed" in cols and "PhotoAmt" in cols:
            return h
    raise FileNotFoundError("train.csv not found under /kaggle/input")


def black_color_id(train_csv):
    for cand in train_csv.parent.rglob("color_labels.csv"):
        labels = pd.read_csv(cand)
        row = labels[labels["ColorName"].astype(str).str.lower() == "black"]
        if len(row):
            return int(row.iloc[0]["ColorID"])
    return 1


def build_xy(df, black):
    desc = df["Description"].fillna("")
    words = desc.str.split().str.len().fillna(0).values.astype(float)
    age_log = np.log1p(df["Age"].values.astype(float))
    is_dog = (df["Type"] == 1).values.astype(float)
    feats = {
        "age_months_log": age_log,
        "fee_log": np.log1p(df["Fee"].values.astype(float)),
        "photo_amt": df["PhotoAmt"].values.astype(float),
        "video_amt": df.get("VideoAmt", pd.Series(0, index=df.index)).values.astype(float),
        "desc_words_log": np.log1p(words),
        "desc_has_exclaim": desc.str.contains("!").values.astype(float),
        "is_dog": is_dog,
        "is_male": (df["Gender"] == 1).values.astype(float),
        "vaccinated_yes": (df["Vaccinated"] == 1).values.astype(float),
        "sterilized_yes": (df["Sterilized"] == 1).values.astype(float),
        "healthy": (df["Health"] == 1).values.astype(float),
        "size_large": (df["MaturitySize"] >= 3).values.astype(float),
        "fur_long": (df["FurLength"] == 3).values.astype(float),
        "color_black": (df["Color1"] == black).values.astype(float),
        "quantity_log": np.log1p(df.get("Quantity", pd.Series(1, index=df.index)).values.astype(float)),
        "age_x_dog": age_log * is_dog,
        "photo_x_desc": df["PhotoAmt"].values.astype(float) * np.log1p(words) / 10.0,
    }
    X = np.column_stack([feats[name] for name in FEATURES])
    y = (df["AdoptionSpeed"] >= 3).astype(int).values
    return X, y


def label_map(train_csv, filename, id_col, name_col):
    for cand in train_csv.parent.rglob(filename):
        labels = pd.read_csv(cand)
        return {int(r[id_col]): str(r[name_col]) for _, r in labels.iterrows()}
    return {}


def add_onehots(df, X, train_csv):
    breed_labels = label_map(train_csv, "breed_labels.csv", "BreedID", "BreedName")
    color_labels = label_map(train_csv, "color_labels.csv", "ColorID", "ColorName")
    cats = {}
    names = list(FEATURES)
    for col, labels, key in [("Breed1", breed_labels, "breed"), ("Color1", color_labels, "color")]:
        top = df[col].fillna(0).astype(int).value_counts().index[:10].tolist()
        cats[key] = [{"code": int(c), "name": labels.get(int(c), str(int(c)))} for c in top]
        for c in top:
            X = np.column_stack([X, (df[col].fillna(0).astype(int) == c).values.astype(float)])
            names.append(f"{key}={labels.get(int(c), int(c))}")
    return X, names, cats


def auc(y, p):
    order = np.argsort(p)
    ranks = np.empty(len(p))
    ranks[order] = np.arange(1, len(p) + 1)
    _, inv, counts = np.unique(p, return_inverse=True, return_counts=True)
    ranks = np.bincount(inv, weights=ranks)[inv] / counts[inv]
    pos, neg = y.sum(), len(y) - y.sum()
    return float((ranks[y == 1].sum() - pos * (pos + 1) / 2) / (pos * neg))


def train_logreg(X, y, epochs=1200, lr=0.1, l2=0.001):
    mu, sd = X.mean(0), X.std(0) + 1e-9
    Z = np.column_stack([np.ones(len(X)), (X - mu) / sd])
    w = np.zeros(Z.shape[1])
    for _ in range(epochs):
        p = 1 / (1 + np.exp(-Z @ w))
        w -= lr * (Z.T @ (p - y) / len(y) + l2 * np.r_[0, w[1:]])
    return w, mu, sd


def predict(model, X):
    w, mu, sd = model
    Z = np.column_stack([np.ones(len(X)), (X - mu) / sd])
    return 1 / (1 + np.exp(-Z @ w))


def main():
    train_csv = find_train_csv()
    print("source:", train_csv)
    df = pd.read_csv(train_csv)
    X, y = build_xy(df, black_color_id(train_csv))
    X, feature_names, categories = add_onehots(df, X, train_csv)
    rng = np.random.default_rng(42)
    idx = rng.permutation(len(y))
    oof = np.zeros(len(y))
    fold_aucs = []
    for k in range(5):
        te = idx[k::5]
        tr = np.setdiff1d(idx, te)
        oof[te] = predict(train_logreg(X[tr], y[tr]), X[te])
        fold_aucs.append(round(auc(y[te], oof[te]), 4))
    p = np.clip(oof, 1e-9, 1 - 1e-9)
    validation = {
        "n": int(len(y)),
        "target": "AdoptionSpeed>=3 (adopted after 30d or never)",
        "positive_rate": round(float(y.mean()), 4),
        "cv_fold_aucs": fold_aucs,
        "oof_auc": round(auc(y, oof), 4),
        "oof_log_loss": round(float(-np.mean(y * np.log(p) + (1 - y) * np.log(1 - p))), 4),
        "oof_brier": round(float(np.mean((oof - y) ** 2)), 4),
        "top_decile_lift": round(float(y[oof >= np.quantile(oof, 0.9)].mean() / y.mean()), 3),
        "rule_baseline_auc": round(auc(y, np.log1p(df["Age"].values.astype(float))
                                       - 0.5 * df["PhotoAmt"].values), 4),
    }
    print("VALIDATION_JSON", json.dumps(validation))
    w, mu, sd = train_logreg(X, y)
    export = {
        "features": feature_names,
        "categories": categories,
        "weights": [round(float(v), 6) for v in w],
        "mu": [round(float(v), 6) for v in mu],
        "sd": [round(float(v), 6) for v in sd],
        "trained_on": "Kaggle-hosted historical PetFinder.my Adoption "
                      "Prediction starter data (AI Fur Good competition "
                      "mount), n=14,993; rules B.6 permit Kaggle-hosted "
                      "historical PetFinder.my datasets",
        "source_path": str(train_csv),
        "source_sha256": hashlib.sha256(train_csv.read_bytes()).hexdigest(),
        "validation": validation,
    }
    print("EXPORT_JSON", json.dumps(export))


if __name__ == "__main__":
    main()
