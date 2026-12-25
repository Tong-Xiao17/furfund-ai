"""Long-stay risk model inference (real-data trained, exported weights).

Trained on the Kaggle-hosted historical PetFinder.my Adoption Prediction
starter data mounted by the AI Fur Good competition (14,993 labelled
profiles; rules B.6 permit historical PetFinder.my datasets hosted on
Kaggle). Target: AdoptionSpeed >= 3 (not adopted within 30 days).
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

# Reason text is built from the animal's actual input value, never from an
# assumed direction: several weights run opposite to intuition (e.g. is_dog
# and photo_x_desc), so a fixed "raising/lowering" label pair cited the
# wrong species / listing quality. Continuous features are described
# relative to the typical (mean) listing, binary features by their actual
# state, and the association direction comes from the signed contribution.
# Interaction terms (age_x_dog, photo_x_desc) and the duplicate color_black
# main effect still affect the score but are not cited as standalone
# reasons, because no single-input wording matches them honestly.
_NOT_CITED = {"age_x_dog", "photo_x_desc", "color_black"}


def _reason_text(name: str, value: float, mean: float, raises: bool) -> str:
    if name == "age_months_log":
        state = ("age above the typical listing age" if value >= mean
                 else "age below the typical listing age")
    elif name == "fee_log":
        state = ("adoption fee above the typical listing" if value >= mean
                 else "adoption fee below the typical listing")
    elif name == "photo_amt":
        state = ("more photos than a typical listing" if value >= mean
                 else "fewer photos than a typical listing")
    elif name == "video_amt":
        state = "video on the listing" if value > 0 else "no video on the listing"
    elif name == "desc_words_log":
        state = ("description longer than a typical listing" if value >= mean
                 else "description shorter than a typical listing")
    elif name == "desc_has_exclaim":
        state = ("exclamation in the description" if value > 0
                 else "no exclamation in the description")
    elif name == "is_dog":
        state = "dog profile" if value > 0 else "cat profile"
    elif name == "is_male":
        state = "male profile" if value > 0 else "female profile"
    elif name == "vaccinated_yes":
        state = "recorded as vaccinated" if value > 0 else "not recorded as vaccinated"
    elif name == "sterilized_yes":
        state = "recorded as sterilised" if value > 0 else "not recorded as sterilised"
    elif name == "healthy":
        state = "recorded as healthy" if value > 0 else "not recorded as fully healthy"
    elif name == "size_large":
        state = "large size" if value > 0 else "not large size"
    elif name == "fur_long":
        state = "long fur" if value > 0 else "fur not recorded as long"
    elif name == "quantity_log":
        state = "listed as a group" if value > 0.7 else "single-animal listing"
    elif name.startswith("breed="):
        state = f"breed ({name.split('=', 1)[1]})"
    elif name.startswith("color="):
        state = f"coat colour ({name.split('=', 1)[1]})"
    else:
        state = name
    direction = ("associated with longer stays" if raises
                 else "associated with faster adoption")
    return f"{state} — {direction} in this historical data"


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
        ((names[i], w[i + 1] * z[i], x[i], mu[i]) for i in range(len(names))
         # Never cite a breed/colour category the animal does not have,
         # and never cite interaction/duplicate terms as standalone reasons.
         if names[i] not in _NOT_CITED
         and not (names[i].startswith(("breed=", "color=")) and x[i] == 0)),
        key=lambda kv: kv[1], reverse=True)
    raises = [{"feature": name, "contribution": round(val, 3),
               "reason": _reason_text(name, value, mean, True)}
              for name, val, value, mean in contributions if val > 0.02][:3]
    lowers = [{"feature": name, "contribution": round(val, 3),
               "reason": _reason_text(name, value, mean, False)}
              for name, val, value, mean in reversed(contributions)
              if val < -0.02][:2]
    band = "high" if risk >= 0.65 else "medium" if risk >= 0.45 else "lower"
    return {
        "longstay_risk": round(risk, 4),
        "risk_band": band,
        "meaning": "Estimated probability this animal is not adopted "
                   "within 30 days, based on "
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
