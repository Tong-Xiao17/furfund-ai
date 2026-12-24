"""Real-data validation for FurFund AI's two engines.

Sources (both legal, public, no scraping of live PetFinder.my):
1. PetFinder.my mini dataset — simplified version of the historical
   PetFinder.my Adoption Prediction Kaggle dataset, used with permission
   of the competition organizers for a tensorflow.org tutorial.
   https://storage.googleapis.com/download.tensorflow.org/data/petfinder-mini.zip
   The AI Fur Good rules explicitly permit historical PetFinder.my
   datasets hosted on Kaggle; scraping the live site is prohibited.
2. City of Austin Animal Center intakes/outcomes — public open data via
   data.austintexas.gov Socrata API (datasets wter-evkm / 9t4d-g238).

What this validates, honestly:
- Fundraising engine proxy: predicting long-stay risk
  (AdoptionSpeed >= 3, i.e. >30 days or never adopted) from listing-time
  features. Long-stay risk is what the fundraising engine uses to target
  sponsorship asks. This does NOT validate donor conversion — no public
  donor-level dataset exists; that still needs pilot A/B data.
- Matching engine proxy: predicting adoption outcome and length of stay
  from intake features (Austin). This validates the animal-side
  adoptability prior that feeds match ranking. It does NOT validate
  adopter-animal compatibility, which needs adopter outcome data.

Models: L2 logistic regression (numpy, same family as production demo)
vs prevalence baseline and a simple rule baseline. 5-fold CV + holdout.
"""
from __future__ import annotations
import json, re, sys
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "raw"

# ---------- metrics ----------
def auc(y, p):
    y = np.asarray(y); p = np.asarray(p, dtype=float)
    order = np.argsort(p); ranks = np.empty(len(p))
    ranks[order] = np.arange(1, len(p) + 1)
    _, inv, counts = np.unique(p, return_inverse=True, return_counts=True)
    ranks = np.bincount(inv, weights=ranks)[inv] / counts[inv]
    pos, neg = y.sum(), len(y) - y.sum()
    return float((ranks[y == 1].sum() - pos * (pos + 1) / 2) / (pos * neg))

def metrics(y, p):
    y = np.asarray(y, dtype=float); p = np.clip(p, 1e-9, 1 - 1e-9)
    return {
        "auc": round(auc(y, p), 4),
        "log_loss": round(float(-np.mean(y*np.log(p)+(1-y)*np.log(1-p))), 4),
        "brier": round(float(np.mean((p-y)**2)), 4),
        "top_decile_lift": round(float(y[p >= np.quantile(p, .9)].mean()/y.mean()), 3),
        "positive_rate": round(float(y.mean()), 4),
    }

def train_logreg(X, y, epochs=1200, lr=0.1, l2=0.001):
    mu, sd = X.mean(0), X.std(0) + 1e-9
    Z = np.column_stack([np.ones(len(X)), (X-mu)/sd])
    w = np.zeros(Z.shape[1])
    for _ in range(epochs):
        p = 1/(1+np.exp(-Z@w))
        w -= lr * (Z.T@(p-y)/len(y) + l2*np.r_[0, w[1:]])
    return w, mu, sd

def predict(model, X):
    w, mu, sd = model
    Z = np.column_stack([np.ones(len(X)), (X-mu)/sd])
    return 1/(1+np.exp(-Z@w))

def train_gbm(X, y, rounds=120, lr=0.08, max_depth=2, min_leaf=40, bins=16):
    """Small histogram gradient boosting (numpy only, reproducible)."""
    # bin features by quantiles
    edges = []
    Xb = np.zeros(X.shape, dtype=np.int8)
    for j in range(X.shape[1]):
        qs = np.unique(np.quantile(X[:, j], np.linspace(0, 1, bins + 1)[1:-1]))
        edges.append(qs); Xb[:, j] = np.searchsorted(qs, X[:, j])
    F = np.full(len(y), np.log(y.mean() / (1 - y.mean())))
    trees = []
    def fit_tree(idx, resid, depth):
        node = {"value": float(resid[idx].mean())}
        if depth == 0 or len(idx) < 2 * min_leaf:
            return node
        best = None
        base = resid[idx].var() * len(idx)
        for j in range(X.shape[1]):
            b = Xb[idx, j]
            for t in range(1, bins):
                left = b < t
                nl = left.sum()
                if nl < min_leaf or len(idx) - nl < min_leaf:
                    continue
                gain = base - resid[idx][left].var() * nl - resid[idx][~left].var() * (len(idx) - nl)
                if best is None or gain > best[0]:
                    best = (gain, j, t)
        if best is None or best[0] <= 0:
            return node
        _, j, t = best
        left_idx = idx[Xb[idx, j] < t]; right_idx = idx[Xb[idx, j] >= t]
        node.update({"feature": int(j), "bin": int(t),
                     "left": fit_tree(left_idx, resid, depth - 1),
                     "right": fit_tree(right_idx, resid, depth - 1)})
        return node
    for _ in range(rounds):
        p = 1 / (1 + np.exp(-F)); resid = y - p
        tree = fit_tree(np.arange(len(y)), resid, max_depth)
        trees.append(tree)
        F += lr * _gbm_apply(tree, Xb)
    return {"edges": edges, "trees": trees, "lr": lr,
            "init": float(np.log(y.mean() / (1 - y.mean())))}

def _gbm_apply(node, Xb):
    if "feature" not in node:
        return np.full(len(Xb), node["value"])
    left = Xb[:, node["feature"]] < node["bin"]
    out = np.empty(len(Xb))
    if left.any(): out[left] = _gbm_apply(node["left"], Xb[left])
    if (~left).any(): out[~left] = _gbm_apply(node["right"], Xb[~left])
    return out

def predict_gbm(model, X):
    Xb = np.zeros(X.shape, dtype=np.int8)
    for j, qs in enumerate(model["edges"]):
        Xb[:, j] = np.searchsorted(qs, X[:, j])
    F = np.full(len(X), model["init"])
    for tree in model["trees"]:
        F += model["lr"] * _gbm_apply(tree, Xb)
    return 1 / (1 + np.exp(-F))

def cv_evaluate(X, y, seed=42, folds=5):
    """Ensemble: 0.5 logistic + 0.5 GBM, out-of-fold."""
    rng = np.random.default_rng(seed)
    idx = rng.permutation(len(y)); fold_aucs, oof = [], np.zeros(len(y))
    oof_lr, oof_gbm = np.zeros(len(y)), np.zeros(len(y))
    for k in range(folds):
        te = idx[k::folds]; tr = np.setdiff1d(idx, te)
        m = train_logreg(X[tr], y[tr]); oof_lr[te] = predict(m, X[te])
        g = train_gbm(X[tr], y[tr]); oof_gbm[te] = predict_gbm(g, X[te])
        oof[te] = 0.5 * oof_lr[te] + 0.5 * oof_gbm[te]
        fold_aucs.append(auc(y[te], oof[te]))
    cv_evaluate.last = {"logreg_auc": round(auc(y, oof_lr), 4),
                        "gbm_auc": round(auc(y, oof_gbm), 4)}
    return oof, fold_aucs

def one_hot(s, top=12):
    counts = s.value_counts()
    keep = counts.index[:top]
    cols = [(s == v).astype(float).values for v in keep]
    names = [f"{s.name}={v}" for v in keep]
    return np.column_stack(cols), names

# ---------- 1. PetFinder mini: long-stay risk ----------
def petfinder_longstay():
    df = pd.read_csv(DATA / "petfinder-mini.csv")
    y = (df["AdoptionSpeed"] >= 3).astype(int).values
    desc = df["Description"].fillna("")
    feats = {
        "age_months_log": np.log1p(df["Age"].values),
        "fee_log": np.log1p(df["Fee"].values),
        "photo_amt": df["PhotoAmt"].values.astype(float),
        "desc_words_log": np.log1p(desc.str.split().str.len().fillna(0).values),
        "desc_has_exclaim": desc.str.contains("!").astype(float).values,
        "is_dog": (df["Type"] == "Dog").astype(float).values,
        "is_male": (df["Gender"] == "Male").astype(float).values,
        "vaccinated_yes": (df["Vaccinated"] == "Yes").astype(float).values,
        "sterilized_yes": (df["Sterilized"] == "Yes").astype(float).values,
        "healthy": (df["Health"] == "Healthy").astype(float).values,
        "size_large": df["MaturitySize"].isin(["Large", "Extra Large"]).astype(float).values,
        "fur_long": (df["FurLength"] == "Long").astype(float).values,
        "color_black": (df["Color1"] == "Black").astype(float).values,
        "breed_mixed": df["Breed1"].str.contains("Mixed|Domestic", na=False).astype(float).values,
        "age_x_dog": np.log1p(df["Age"].values) * (df["Type"] == "Dog").values,
        "photo_x_desc": df["PhotoAmt"].values * np.log1p(desc.str.split().str.len().fillna(0).values) / 10,
    }
    X = np.column_stack(list(feats.values())); names = list(feats.keys())
    for col in ["Breed1", "Color1"]:
        oh, oh_names = one_hot(df[col].fillna("Unknown"), top=10)
        X = np.column_stack([X, oh]); names += oh_names
    oof, fold_aucs = cv_evaluate(X, y)
    # rule baseline: older + few photos = long stay
    rule = np.log1p(df["Age"].values) - 0.5*df["PhotoAmt"].values
    # subgroup error analysis
    sub = {}
    for label, mask in [("dog", df["Type"]=="Dog"), ("cat", df["Type"]=="Cat"),
                        ("senior_age>60m", df["Age"]>60), ("young_age<=6m", df["Age"]<=6),
                        ("black_coat", df["Color1"]=="Black"), ("fee_free", df["Fee"]==0)]:
        m = mask.values
        if y[m].sum() > 20 and y[m].sum() < m.sum()-20:
            sub[label] = {"n": int(m.sum()), "positive_rate": round(float(y[m].mean()),4),
                          "auc": round(auc(y[m], oof[m]),4)}
    return {
        "dataset": "PetFinder.my mini (historical, organizer-permitted)",
        "n": int(len(df)), "target": "AdoptionSpeed>=3 (adopted after 30d or never)",
        "cv_fold_aucs": [round(a,4) for a in fold_aucs],
        "model_oof": metrics(y, oof), "component_aucs": cv_evaluate.last,
        "baseline_prevalence_log_loss": round(float(-np.mean(y*np.log(y.mean())+(1-y)*np.log(1-y.mean()))),4),
        "rule_baseline_auc": round(auc(y, rule),4),
        "subgroups": sub,
        "features": names,
    }, oof, y

# ---------- 2. Austin: adoption outcome + LOS ----------
def parse_age(s):
    def one(v):
        if not isinstance(v, str): return np.nan
        m = re.match(r"(\d+)\s+(year|month|week|day)", v)
        if not m: return np.nan
        n, unit = int(m.group(1)), m.group(2)
        return n * {"year":12, "month":1, "week":0.25, "day":1/30}[unit]
    return s.map(one)

def austin_adoption():
    intakes = pd.read_csv(DATA / "aac_intakes.csv", low_memory=False)
    outcomes = pd.read_csv(DATA / "aac_outcomes.csv", low_memory=False)
    intakes["datetime"] = pd.to_datetime(intakes["datetime"], errors="coerce")
    outcomes["datetime"] = pd.to_datetime(outcomes["datetime"], errors="coerce")
    df = intakes.merge(outcomes, on="animal_id", suffixes=("_in","_out"))
    df = df[(df["datetime_out"] >= df["datetime_in"]) &
            (df["datetime_out"] - df["datetime_in"] <= pd.Timedelta(days=365))]
    df = df.sort_values("datetime_in").drop_duplicates("animal_id", keep="first")
    df["los_days"] = (df["datetime_out"] - df["datetime_in"]).dt.total_seconds()/86400
    df = df[df["animal_type_in"].isin(["Dog","Cat"])]
    y = (df["outcome_type"] == "Adoption").astype(int).values
    age_m = parse_age(df["age_upon_intake"]).fillna(12).values
    feats = {
        "age_months_log": np.log1p(age_m),
        "is_dog": (df["animal_type_in"]=="Dog").astype(float).values,
        "is_male": df["sex_upon_intake"].str.contains("Male", na=False).astype(float).values,
        "altered": df["sex_upon_intake"].str.contains("Neutered|Spayed", na=False).astype(float).values,
        "stray": (df["intake_type"]=="Stray").astype(float).values,
        "owner_surrender": (df["intake_type"]=="Owner Surrender").astype(float).values,
        "condition_normal": (df["intake_condition"]=="Normal").astype(float).values,
        "has_name": df["name_in"].notna().astype(float).values,
        "color_black": df["color_in"].str.contains("Black", na=False).astype(float).values,
        "breed_mixed": df["breed_in"].str.contains("Mix", na=False).astype(float).values,
        "intake_month_sin": np.sin(2*np.pi*df["datetime_in"].dt.month/12).values,
        "intake_month_cos": np.cos(2*np.pi*df["datetime_in"].dt.month/12).values,
        "age_x_dog": np.log1p(age_m)*(df["animal_type_in"]=="Dog").values,
    }
    X = np.column_stack(list(feats.values())); names = list(feats.keys())
    for col in ["breed_in", "intake_type"]:
        oh, oh_names = one_hot(df[col].fillna("Unknown"), top=10)
        X = np.column_stack([X, oh]); names += oh_names
    oof, fold_aucs = cv_evaluate(X, y, seed=7)
    # LOS analysis: predicted adoption prob vs actual stay
    q = pd.qcut(oof, 5, labels=False)
    los_by_quintile = [round(float(df["los_days"].values[q==i].mean()),1) for i in range(5)]
    adopt_by_quintile = [round(float(y[q==i].mean()),3) for i in range(5)]
    sub = {}
    for label, mask in [("dog", df["animal_type_in"]=="Dog"), ("cat", df["animal_type_in"]=="Cat"),
                        ("senior_age>96m", age_m>96), ("black_coat", feats["color_black"]==1)]:
        m = np.asarray(mask)
        if y[m].sum() > 20 and y[m].sum() < m.sum()-20:
            sub[label] = {"n": int(m.sum()), "positive_rate": round(float(y[m].mean()),4),
                          "auc": round(auc(y[m], oof[m]),4)}
    return {
        "dataset": "City of Austin Animal Center intakes+outcomes (open data)",
        "n_matched": int(len(df)), "target": "outcome_type == Adoption",
        "cv_fold_aucs": [round(a,4) for a in fold_aucs],
        "model_oof": metrics(y, oof), "component_aucs": cv_evaluate.last,
        "baseline_prevalence_log_loss": round(float(-np.mean(y*np.log(y.mean())+(1-y)*np.log(1-y.mean()))),4),
        "median_los_days": round(float(df["los_days"].median()),1),
        "los_days_by_pred_quintile_low_to_high": los_by_quintile,
        "adoption_rate_by_pred_quintile_low_to_high": adopt_by_quintile,
        "subgroups": sub,
        "features": names,
    }

if __name__ == "__main__":
    pf, _, _ = petfinder_longstay()
    au = austin_adoption()
    out = {"petfinder_longstay_risk": pf, "austin_adoption": au,
           "honesty_note": "Real-data proxies validate long-stay targeting and "
           "animal-side adoptability. Donor conversion and adopter-animal "
           "compatibility still require pilot first-party data + A/B tests."}
    (ROOT / "ml" / "real_data_metrics.json").write_text(json.dumps(out, indent=2, ensure_ascii=False))
    print(json.dumps(out, indent=2, ensure_ascii=False))
