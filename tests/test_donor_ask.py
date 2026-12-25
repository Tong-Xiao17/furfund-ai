"""Round 8 regression tests: suggested ask must vary with donor type.

Before the fix, 20,000 random inputs all recommended RM120. These tests pin
the fixed behaviour on the synthetic-data prototype only.
"""
import json, sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import numpy as np

from ml.model import ASK_OPTIONS, FEATURES, generate, predict, recommend

ROOT = Path(__file__).resolve().parents[1]
MODEL = json.loads((ROOT / "ml/model.json").read_text())
W = np.array(MODEL["weights"])


def best_asks(X):
    ev = np.column_stack([
        predict(W, np.column_stack([X[:, :6], np.full(len(X), a), X[:, 7:]])) * a
        for a in ASK_OPTIONS
    ])
    return np.array(ASK_OPTIONS)[ev.argmax(axis=1)]


def test_random_inputs_at_least_three_amounts():
    X, _, _, _ = generate(n=20000, seed=20251225)
    dist = Counter(best_asks(X).tolist())
    assert len(dist) >= 3, dist
    # The old failure mode: everything at the RM120 cap.
    assert dist[120] < len(X), dist


def test_returning_donor_never_lower_than_first_time():
    X, _, _, _ = generate(n=20000, seed=20251225)
    first = X.copy(); first[:, 10] = 0
    returning = X.copy(); returning[:, 10] = 1
    assert (best_asks(returning) >= best_asks(first)).all()


def test_campaign_cards_differ_by_donor_type():
    campaigns = [
        {"urgency": .9, "medical_need": .95, "story_quality": .82, "photo_quality": .78,
         "social_proof": .45, "donor_affinity": .65, "channel_social": 1, "weekend": 0,
         "senior_animal": 0},
        {"urgency": .45, "medical_need": .35, "story_quality": .9, "photo_quality": .88,
         "social_proof": .7, "donor_affinity": .55, "channel_social": 1, "weekend": 1,
         "senior_animal": 0},
        {"urgency": .7, "medical_need": .8, "story_quality": .72, "photo_quality": .66,
         "social_proof": .25, "donor_affinity": .5, "channel_social": 0, "weekend": 0,
         "senior_animal": 1},
    ]
    for features in campaigns:
        first = recommend(W, {**features, "donor_type": "first_time"})["recommended"]
        returning = recommend(W, {**features, "donor_type": "returning"})["recommended"]
        assert returning["ask_amount_rm"] >= first["ask_amount_rm"]
    first_asks = {recommend(W, {**f, "donor_type": "first_time"})["recommended"]["ask_amount_rm"]
                  for f in campaigns}
    assert first_asks != {120}, first_asks


def test_sections_one_and_three_unchanged_markers():
    docs = (ROOT / "docs/index.html").read_text()
    # Section 1 deployed-model numbers and section 3 matching stay as published.
    assert "0.678" in docs and "0.670" in docs
    assert "Main reasons:" in docs
    assert 'id="donor_type"' in docs
    assert "ask:120" not in docs


def test_model_metrics_record_assumptions():
    metrics = MODEL["metrics"]
    assert MODEL["features"] == FEATURES
    assert "returning_donor" in FEATURES
    assert metrics["assumptions"]["ask_sensitivity_per_rm_base"] == 0.04
    ev = metrics["expected_value_vs_fixed_rm30"]["all"]
    assert ev["recommended_mean_expected_value_rm"] > ev["fixed_rm30_mean_expected_value_rm"]


if __name__ == "__main__":
    test_random_inputs_at_least_three_amounts()
    test_returning_donor_never_lower_than_first_time()
    test_campaign_cards_differ_by_donor_type()
    test_sections_one_and_three_unchanged_markers()
    test_model_metrics_record_assumptions()
    X, _, _, _ = generate(n=20000, seed=20251225)
    print("donor ask tests passed", dict(sorted(Counter(best_asks(X).tolist()).items())))
