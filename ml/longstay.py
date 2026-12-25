"""Long-stay risk model inference (real-data trained, exported weights).

Trained on the Kaggle-hosted historical PetFinder.my Adoption Prediction
starter data mounted by the AI Fur Good competition (14,993 labelled
profiles; rules B.6 permit historical PetFinder.my datasets hosted on
Kaggle). Target: AdoptionSpeed >= 3 (adopted after 30 days, or never).
Training/export runs on Kaggle (ml/train_longstay_kaggle.py) because the
data file is only mounted there and is never redistributed in this repo;
the exported logistic-regression weights live in ml/longstay_model.json.

This is the product's primary model: it scores a newly entered animal,
shows the main reasons, and decides fundraising priority order. The
donation-ask and adoption-match models remain synthetic-data prototypes
and are labelled as such wherever they appear.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

FEATURES = [
    "age_months_log", "fee_log", "photo_amt", "video_amt", "desc_words_log",
    "desc_has_exclaim", "is_dog", "is_male", "vaccinated_yes",
    "sterilized_yes", "healthy", "size_large", "fur_long", "color_black",
    "quantity_log", "age_x_dog", "photo_x_desc",
]

# (label when contribution raises risk, label when it lowers risk)
REASON_LABELS = {
    "age_months_log": ("older animals wait longer", "young age helps adoption"),
    "fee_log": ("higher adoption fee", "low or no adoption fee"),
    "photo_amt": ("few photos on the listing", "plenty of photos on the listing"),
    "video_amt": ("video profile associated with longer stays", "video profile associated with faster adoption"),
    "desc_words_log": ("short description", "detailed description"),
    "desc_has_exclaim": ("description tone", "engaging description tone"),
    "is_dog": ("dogs wait longer than cats in this data",
               "cats are adopted faster in this data"),
    "is_male": ("gender profile associated with longer stays",
                "gender profile associated with faster adoption"),
    "vaccinated_yes": ("vaccination profile associated with longer stays",
                       "vaccination profile associated with faster adoption"),
    "sterilized_yes": ("sterilisation profile associated with longer stays",
                       "sterilisation profile associated with faster adoption"),
    "healthy": ("health profile associated with longer stays",
                "health profile associated with faster adoption"),
    "size_large": ("size profile associated with longer stays",
                   "size profile associated with faster adoption"),
    "fur_long": ("long fur needs more grooming", "shorter fur, easier care"),
    "color_black": ("black coat is overlooked in listings",
                    "coat colour is not a barrier here"),
    "quantity_log": ("listed as a group, harder to place",
                     "single-animal listing"),
    "age_x_dog": ("age and species combination associated with longer stays", "age and species combination associated with faster adoption"),
    "photo_x_desc": ("photos and description together are thin",
                     "photos plus description tell the story well"),
}


def _num(value, default=0.0):
    try:
        return float(value)
    except (TypeError, ValueError):
        return default


def build_features(animal: dict) -> list[float]:
    """Map a product-form animal dict to the training feature vector.

    Accepts friendly values (species 'dog'/'cat', vaccinated 'yes'/'no',
    health 'healthy'/..., maturity_size 'large'/..., fur_length 'long'/...)
    and also raw numeric codes, so API callers and tests stay simple.
    """
    age = max(_num(animal.get("age_months"), 12), 0)
    fee = max(_num(animal.get("fee_rm", animal.get("fee")), 0), 0)
    photos = max(_num(animal.get("photo_amt"), 0), 0)
    videos = max(_num(animal.get("video_amt"), 0), 0)
    desc = str(animal.get("description") or "")
    words = len(desc.split())
    if "desc_words" in animal:
        words = int(_num(animal.get("desc_words"), words))
    is_dog = 1.0 if str(animal.get("species", "cat")).lower() in ("dog", "1") else 0.0
    is_male = 1.0 if str(animal.get("gender", "")).lower() in ("male", "1") else 0.0

    def yes(key):
        v = animal.get(key)
        return 1.0 if v is True or str(v).lower() in ("yes", "true", "1") else 0.0

    healthy = 1.0 if str(animal.get("health", "")).lower() in ("healthy", "1") else 0.0
    size_large = 1.0 if str(animal.get("maturity_size", "")).lower() in (
        "large", "extra large", "extra_large", "3", "4") else 0.0
    fur_long = 1.0 if str(animal.get("fur_length", "")).lower() in ("long", "3") else 0.0
    black = 1.0 if animal.get("color_black") is True or str(
        animal.get("color", "")).lower() == "black" else 0.0
    quantity = max(_num(animal.get("quantity"), 1), 1)
    age_log = math.log1p(age)
    desc_log = math.log1p(words)
    return [
        age_log, math.log1p(fee), photos, videos, desc_log,
        1.0 if "!" in desc else 0.0, is_dog, is_male,
        yes("vaccinated"), yes("sterilized"), healthy, size_large,
        fur_long, black, math.log1p(quantity), age_log * is_dog,
        photos * desc_log / 10.0,
    ]


def load_model(path=None):
    p = Path(path) if path else Path(__file__).with_name("longstay_model.json")
    return json.loads(p.read_text())


def score_longstay(model: dict, animal: dict) -> dict:
    """Risk probability + main reasons for one newly entered animal."""
    x = build_features(animal)
    names = list(FEATURES)
    cats = model.get("categories") or {}
    for key in ("breed", "color"):
        chosen = str(animal.get(key) or "").strip().lower()
        for cat in cats.get(key, []):
            x.append(1.0 if chosen == str(cat["name"]).lower() else 0.0)
            names.append(f"{key}={cat['name']}")
    w, mu, sd = model["weights"], model["mu"], model["sd"]
    z = [(x[i] - mu[i]) / sd[i] for i in range(len(names))]
    logit = w[0] + sum(w[i + 1] * z[i] for i in range(len(names)))
    risk = 1.0 / (1.0 + math.exp(-logit))
    contributions = sorted(
        ((names[i], w[i + 1] * z[i]) for i in range(len(names))
         # Never cite a breed/colour category the animal does not have.
         if not (names[i].startswith(("breed=", "color=")) and x[i] == 0)),
        key=lambda kv: kv[1], reverse=True)
    def label(name, idx):
        if name in REASON_LABELS:
            return REASON_LABELS[name][idx]
        kind, _, value = name.partition("=")
        return (f"{kind} ({value}) associated with longer stays"
                if idx == 0 else
                f"{kind} ({value}) associated with faster adoption")
    raises = [{"feature": name, "contribution": round(val, 3),
               "reason": label(name, 0)}
              for name, val in contributions if val > 0.02][:3]
    lowers = [{"feature": name, "contribution": round(val, 3),
               "reason": label(name, 1)}
              for name, val in reversed(contributions) if val < -0.02][:2]
    band = "high" if risk >= 0.65 else "medium" if risk >= 0.45 else "lower"
    return {
        "longstay_risk": round(risk, 4),
        "risk_band": band,
        "meaning": "Estimated probability this animal waits more than "
                   "30 days to be adopted (or is not adopted), based on "
                   "historical PetFinder.my listings.",
        "reasons_raising_risk": raises,
        "reasons_lowering_risk": lowers,
        "fundraising_priority": (
            "Priority sponsorship target: show this animal first in "
            "fundraising asks." if band == "high" else
            "Standard fundraising order; keep monitoring." if band == "medium"
            else "Lower long-stay risk; standard ask is fine."),
        "model": {
            "type": "L2 logistic regression (exported weights)",
            "trained_on": model.get("trained_on"),
            "validation": model.get("validation"),
            "data_notice": "Real historical data model. Not synthetic.",
        },
    }
