"""Long-stay model: real-data weights, new-animal scoring, priority order."""
import json, sys
from pathlib import Path
root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))
from ml.longstay import FEATURES, load_model, score_longstay

model = load_model()
assert model["features"][:len(FEATURES)] == FEATURES
assert len(model["weights"]) == len(model["features"]) + 1
v = model["validation"]
assert v["n"] == 14993 and v["oof_auc"] > v["rule_baseline_auc"], v
assert "Kaggle-hosted" in model["trained_on"]

senior = {"species": "dog", "age_months": 108, "fee_rm": 0, "photo_amt": 2,
          "description": "Senior dog on daily medication.", "gender": "male",
          "vaccinated": "yes", "sterilized": "yes", "health": "minor",
          "maturity_size": "large", "fur_length": "medium", "color": "black"}
young = {"species": "cat", "age_months": 4, "fee_rm": 50, "photo_amt": 8,
         "video_amt": 1, "description": "Playful kitten who loves people!",
         "gender": "female", "vaccinated": "yes", "sterilized": "yes",
         "health": "healthy", "maturity_size": "small",
         "fur_length": "short", "color": "orange"}
rs, ry = score_longstay(model, senior), score_longstay(model, young)
assert rs["longstay_risk"] > ry["longstay_risk"], (rs, ry)
assert rs["reasons_raising_risk"] and rs["fundraising_priority"]
# Edge cases must not break: empty / junk input still scores.
edge = score_longstay(model, {})
assert 0 < edge["longstay_risk"] < 1
print("longstay tests passed", v, "senior", rs["longstay_risk"], "young", ry["longstay_risk"])
