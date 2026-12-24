"""Tests for the adoption-match engine and its API endpoints."""
import json, subprocess, sys, time, urllib.request
from pathlib import Path

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))
from ml.match import CATALOG, hard_constraint_violations, pair_features, rank_matches

model = json.loads((root / "ml/match_model.json").read_text())
w = model["weights"]
assert model["metrics"]["auc"] > 0.55, model["metrics"]
assert 0.2 < model["metrics"]["positive_rate"] < 0.8, model["metrics"]

# Calm, experienced, mostly-at-home adopter who is allergic to cats.
adopter = {"activity": 0.3, "home_size": 0.6, "experience": 0.8, "hours_alone": 3,
           "affection_wanted": 0.8, "grooming_tolerance": 0.6,
           "preferred_age_years": 8, "medical_capacity": 0.9, "allergy": "cat"}
result = rank_matches(w, adopter)
ranked_ids = [r["id"] for r in result["ranked"]]
assert ranked_ids, result
assert all(r["species"] == "dog" for r in result["ranked"]), result
assert {e["id"] for e in result["excluded"]} == {"demo-milo", "demo-kiki", "demo-momo"}
assert result["ranked"][0]["id"] == "demo-bao", result["ranked"]  # senior calm dog
assert all(0 < r["match_score"] < 1 and len(r["top_reasons"]) == 3
           for r in result["ranked"])
scores = [r["match_score"] for r in result["ranked"]]
assert scores == sorted(scores, reverse=True)

# Hard constraints: long hours alone excludes the high-anxiety dog.
busy = dict(adopter, allergy=None, hours_alone=11)
rex = next(a for a in CATALOG if a["id"] == "demo-rex")
assert hard_constraint_violations(busy, rex)
assert all(0 <= f <= 1 for f in pair_features(adopter, rex))

# API round-trip on a throwaway port.
p = subprocess.Popen([sys.executable, str(root / "app/server.py"), "18766"],
                     stdout=subprocess.PIPE, text=True)
try:
    for _ in range(120):  # server import is slow while ITU rerank saturates CPU
        try:
            animals = json.load(urllib.request.urlopen("http://127.0.0.1:18766/api/animals", timeout=2)); break
        except Exception:
            time.sleep(0.5)
    else:
        raise RuntimeError("server did not start within 60s")
    if False:
        animals = json.load(urllib.request.urlopen("http://127.0.0.1:18766/api/animals"))
    assert len(animals["animals"]) == len(CATALOG)
    req = urllib.request.Request(
        "http://127.0.0.1:18766/api/match",
        data=json.dumps(adopter).encode(),
        headers={"Content-Type": "application/json"})
    api_result = json.load(urllib.request.urlopen(req))
    assert api_result["ranked"][0]["id"] == "demo-bao", api_result
    print("match tests passed", model["metrics"])
finally:
    p.terminate()
