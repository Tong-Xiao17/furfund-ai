"""Adoption-match model (second FurFund AI engine), synthetic data only.

No PetFinder.my site/app/API data and no real adoption listings are used.
The animal catalog below is fictional demo data. The synthetic generator
encodes plausible adopter-animal compatibility relationships purely to
prototype and validate the pipeline; before any real deployment it must be
replaced or calibrated with consented first-party shelter outcome data.

Design notes for the competition writeup:
- Hard constraints run before scoring (allergy, hours alone vs separation
  anxiety, experience vs medical/behaviour needs, home size vs animal size),
  so an incompatible animal is never merely ranked lower.
- The score is a logistic-regression probability with per-feature
  contributions, so every recommendation can show its top reasons.
"""
from __future__ import annotations
import json, math
from pathlib import Path
import numpy as np

FEATURES = ["energy_gap", "size_fit", "experience_fit", "alone_fit",
            "affection_match", "grooming_fit", "age_fit", "medical_fit"]

# Fictional demo catalog (not real listings).
CATALOG = [
    {"id": "demo-milo", "name": "Milo (fictional demo)", "species": "cat",
     "size": 0.2, "energy": 0.6, "affection": 0.8, "grooming": 0.3,
     "age_years": 2, "medical_need": 0.9, "separation_anxiety": 0.3,
     "experience_needed": 0.7},
    {"id": "demo-luna", "name": "Luna (fictional demo)", "species": "dog",
     "size": 0.5, "energy": 0.7, "affection": 0.9, "grooming": 0.5,
     "age_years": 1, "medical_need": 0.2, "separation_anxiety": 0.6,
     "experience_needed": 0.4},
    {"id": "demo-bao", "name": "Bao (fictional demo)", "species": "dog",
     "size": 0.4, "energy": 0.3, "affection": 0.7, "grooming": 0.4,
     "age_years": 9, "medical_need": 0.8, "separation_anxiety": 0.4,
     "experience_needed": 0.6},
    {"id": "demo-kiki", "name": "Kiki (fictional demo)", "species": "cat",
     "size": 0.2, "energy": 0.4, "affection": 0.5, "grooming": 0.8,
     "age_years": 4, "medical_need": 0.1, "separation_anxiety": 0.1,
     "experience_needed": 0.2},
    {"id": "demo-rex", "name": "Rex (fictional demo)", "species": "dog",
     "size": 0.9, "energy": 0.95, "affection": 0.6, "grooming": 0.3,
     "age_years": 3, "medical_need": 0.1, "separation_anxiety": 0.8,
     "experience_needed": 0.8},
    {"id": "demo-momo", "name": "Momo (fictional demo)", "species": "cat",
     "size": 0.25, "energy": 0.25, "affection": 0.95, "grooming": 0.6,
     "age_years": 7, "medical_need": 0.4, "separation_anxiety": 0.5,
     "experience_needed": 0.3},
]

REASON_TEXT = {
    "energy_gap": "activity level is close to yours",
    "size_fit": "size fits your home",
    "experience_fit": "care needs match your experience",
    "alone_fit": "copes with your hours away from home",
    "affection_match": "affection level matches what you asked for",
    "grooming_fit": "grooming needs fit your routine",
    "age_fit": "age fits your preference",
    "medical_fit": "medical needs are within what you can support",
}


def pair_features(adopter: dict, animal: dict) -> list[float]:
    """All features are in [0, 1]; higher means a better fit."""
    return [
        1 - abs(adopter["activity"] - animal["energy"]),
        1 - max(0.0, animal["size"] - adopter["home_size"]),
        1 - max(0.0, animal["experience_needed"] - adopter["experience"]),
        1 - animal["separation_anxiety"] * min(adopter["hours_alone"] / 12, 1),
        1 - abs(adopter["affection_wanted"] - animal["affection"]),
        1 - max(0.0, animal["grooming"] - adopter["grooming_tolerance"]),
        1 - min(abs(adopter["preferred_age_years"] - animal["age_years"]) / 10, 1),
        1 - max(0.0, animal["medical_need"] - adopter["medical_capacity"]),
    ]


def hard_constraint_violations(adopter: dict, animal: dict) -> list[str]:
    out = []
    if adopter.get("allergy") == animal["species"]:
        out.append(f"allergy: adopter is allergic to {animal['species']}s")
    if adopter["hours_alone"] >= 10 and animal["separation_anxiety"] >= 0.7:
        out.append("alone time: high separation anxiety vs 10+ hours alone")
    if adopter["experience"] < 0.25 and animal["experience_needed"] >= 0.7:
        out.append("experience: first-time adopter vs high care needs")
    if animal["size"] - adopter["home_size"] >= 0.5:
        out.append("home size: animal far too large for the home")
    return out


def _random_adopter(rng):
    return {"activity": rng.beta(2, 2), "home_size": rng.beta(2, 2),
            "experience": rng.beta(2, 3), "hours_alone": rng.uniform(0, 12),
            "affection_wanted": rng.beta(3, 2), "grooming_tolerance": rng.beta(2, 2),
            "preferred_age_years": rng.uniform(0, 12), "medical_capacity": rng.beta(2, 3),
            "allergy": None}


def _random_animal(rng):
    return {"species": rng.choice(["cat", "dog"]), "size": rng.beta(2, 2),
            "energy": rng.beta(2, 2), "affection": rng.beta(3, 2),
            "grooming": rng.beta(2, 3), "age_years": rng.uniform(0, 14),
            "medical_need": rng.beta(2, 4), "separation_anxiety": rng.beta(2, 3),
            "experience_needed": rng.beta(2, 3)}


def generate(n=8000, seed=7):
    rng = np.random.default_rng(seed)
    X = np.empty((n, len(FEATURES)))
    for i in range(n):
        X[i] = pair_features(_random_adopter(rng), _random_animal(rng))
    logit = (-6.9 + 1.5 * X[:, 0] + 1.1 * X[:, 1] + 1.3 * X[:, 2] + 1.2 * X[:, 3]
             + 0.9 * X[:, 4] + 0.6 * X[:, 5] + 0.5 * X[:, 6] + 1.0 * X[:, 7]
             + 0.7 * X[:, 0] * X[:, 3])
    p = 1 / (1 + np.exp(-logit))
    y = rng.binomial(1, p)
    return X, y, p


def _design(X):
    X = np.asarray(X, dtype=float)
    return np.column_stack([np.ones(len(X)), X, X[:, 0] * X[:, 3]])


def train(X, y, epochs=900, lr=0.15, l2=0.002):
    Z = _design(X); w = np.zeros(Z.shape[1])
    for _ in range(epochs):
        p = 1 / (1 + np.exp(-Z @ w))
        w -= lr * (Z.T @ (p - y) / len(y) + l2 * np.r_[0, w[1:]])
    return w


def predict(w, X):
    return 1 / (1 + np.exp(-_design(np.atleast_2d(X)) @ w))


def auc(y, p):
    order = np.argsort(p); ranks = np.empty(len(p))
    ranks[order] = np.arange(1, len(p) + 1)
    _, inv, counts = np.unique(p, return_inverse=True, return_counts=True)
    ranks = np.bincount(inv, weights=ranks)[inv] / counts[inv]
    pos = y.sum(); neg = len(y) - pos
    return float((ranks[y == 1].sum() - pos * (pos + 1) / 2) / (pos * neg))


def evaluate(seed=7):
    X, y, _ = generate(seed=seed)
    rng = np.random.default_rng(seed)
    idx = rng.permutation(len(y)); cut = int(0.8 * len(y))
    tr, te = idx[:cut], idx[cut:]
    w = train(X[tr], y[tr]); p = predict(w, X[te])
    base = np.repeat(y[tr].mean(), len(te))
    metrics = {
        "data_source": "synthetic generator in ml/match.py; no PetFinder.my data, fictional catalog",
        "n": len(y), "train_n": len(tr), "test_n": len(te),
        "positive_rate": round(float(y.mean()), 4),
        "auc": round(auc(y[te], p), 4), "baseline_auc": 0.5,
        "log_loss": round(float(-np.mean(y[te] * np.log(np.clip(p, 1e-9, 1))
                                          + (1 - y[te]) * np.log(np.clip(1 - p, 1e-9, 1)))), 4),
        "baseline_log_loss": round(float(-np.mean(y[te] * np.log(base)
                                                  + (1 - y[te]) * np.log(1 - base))), 4),
        "brier": round(float(np.mean((p - y[te]) ** 2)), 4),
        "top_decile_lift": round(float(y[te][p >= np.quantile(p, 0.9)].mean() / y[te].mean()), 3),
    }
    return w, metrics


def rank_matches(w, adopter: dict, catalog=CATALOG):
    ranked, excluded = [], []
    for animal in catalog:
        violations = hard_constraint_violations(adopter, animal)
        if violations:
            excluded.append({"id": animal["id"], "name": animal["name"],
                             "excluded_reasons": violations})
            continue
        feats = pair_features(adopter, animal)
        score = float(predict(w, [feats])[0])
        contributions = sorted(
            ((FEATURES[i], float(w[i + 1] * feats[i])) for i in range(len(FEATURES))),
            key=lambda kv: kv[1], reverse=True)
        ranked.append({
            "id": animal["id"], "name": animal["name"], "species": animal["species"],
            "match_score": round(score, 4),
            "top_reasons": [REASON_TEXT[name] for name, _ in contributions[:3]],
            "feature_fit": {FEATURES[i]: round(feats[i], 3) for i in range(len(FEATURES))},
        })
    ranked.sort(key=lambda r: r["match_score"], reverse=True)
    return {"ranked": ranked, "excluded": excluded,
            "data_notice": "Fictional demo catalog and synthetic-data prototype; "
                           "no PetFinder.my listings or data."}


if __name__ == "__main__":
    w, metrics = evaluate()
    out = Path(__file__).with_name("match_model.json")
    out.write_text(json.dumps({"features": FEATURES, "weights": w.tolist(),
                               "metrics": metrics}, indent=2))
    print(json.dumps(metrics, indent=2))
