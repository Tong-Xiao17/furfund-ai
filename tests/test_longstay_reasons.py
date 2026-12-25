"""Round 6 regression: reason text must match the animal's actual inputs.

Weights run opposite to intuition for some features (is_dog, photo_x_desc),
so fixed raising/lowering labels cited the wrong species / listing quality.
Scores must stay exactly as before; only the wording changes.
"""
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))
from ml.longstay import load_model, score_longstay

model = load_model()


def reasons(result):
    return [r["reason"] for r in
            result["reasons_raising_risk"] + result["reasons_lowering_risk"]]


default_dog = {"species": "dog", "age_months": 108, "fee_rm": 0,
               "photo_amt": 2, "video_amt": 0, "gender": "male",
               "vaccinated": "yes", "sterilized": "yes", "health": "minor",
               "maturity_size": "large", "fur_length": "medium",
               "color": "Black",
               "description": "Bao is a senior dog on daily medication.",
               "quantity": 1, "breed": ""}
r = score_longstay(model, default_dog)
assert r["longstay_risk"] == 0.7755, r  # 78%, unchanged
assert not any("cat" in x for x in reasons(r)), reasons(r)

cat = {"species": "cat", "age_months": 6, "fee_rm": 0, "photo_amt": 5,
       "video_amt": 0, "gender": "female", "vaccinated": "yes",
       "sterilized": "no", "health": "healthy", "maturity_size": "small",
       "fur_length": "short", "color": "Brown",
       "description": " ".join(["word"] * 20), "quantity": 1,
       "breed": "Domestic Short Hair"}
r = score_longstay(model, cat)
assert r["longstay_risk"] == 0.5413, r
assert not any("dog" in x for x in reasons(r)), reasons(r)

puppy = {"species": "dog", "age_months": 3, "fee_rm": 0, "photo_amt": 8,
         "video_amt": 0, "gender": "female", "vaccinated": "yes",
         "sterilized": "no", "health": "healthy", "maturity_size": "small",
         "fur_length": "short", "color": "Brown",
         "description": " ".join(["word"] * 19), "quantity": 1,
         "breed": "Mixed Breed"}
r = score_longstay(model, puppy)
assert r["longstay_risk"] == 0.5747, r
assert not any("thin" in x or "cat" in x for x in reasons(r)), reasons(r)
assert not any(x.startswith("fewer photos") for x in reasons(r)), reasons(r)

# Fundraising order unchanged: Bao, Milo, Luna.
campaigns = {
    "Bao": dict(default_dog, color="black", breed=""),
    "Milo": {"species": "cat", "age_months": 24, "fee_rm": 0, "photo_amt": 3,
             "video_amt": 0, "gender": "male", "vaccinated": "yes",
             "sterilized": "yes", "health": "minor",
             "maturity_size": "small", "fur_length": "short",
             "color": "orange", "quantity": 1,
             "description": "Milo needs urgent surgery and a quiet foster home."},
    "Luna": {"species": "dog", "age_months": 12, "fee_rm": 100,
             "photo_amt": 6, "video_amt": 1, "gender": "female",
             "vaccinated": "yes", "sterilized": "yes", "health": "healthy",
             "maturity_size": "medium", "fur_length": "short",
             "color": "brown", "quantity": 1,
             "description": "Luna is a cheerful young dog who loves people, "
                            "walks, and learning new tricks every day!"},
}
order = sorted(campaigns,
               key=lambda n: -score_longstay(model, campaigns[n])["longstay_risk"])
assert order == ["Bao", "Milo", "Luna"], order
print("longstay reason tests passed; order", order)
