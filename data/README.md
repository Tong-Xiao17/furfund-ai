# Real data (download/mount, not redistributed here)
- PetFinder.my historical (round 3, 2026-12-25): Kaggle-hosted starter data
  of the AI Fur Good competition, `petfinder-adoption-prediction/train/train.csv`
  (14,993 labelled profiles), mounted at /kaggle/input when the competition
  data source is attached. Rules B.6 permit historical PetFinder.my datasets
  hosted on Kaggle. Run: python3 ml/kaggle_petfinder_validation.py
  The earlier TensorFlow-hosted petfinder-mini extract is superseded and no
  longer used for reported metrics.
- Austin intakes: https://data.austintexas.gov/resource/wter-evkm.csv?$limit=50000
- Austin outcomes: https://data.austintexas.gov/resource/9t4d-g238.csv?$limit=50000
Place Austin CSVs in data/raw/ then run: python3 ml/real_data_validation.py
(that script's PetFinder-mini section is legacy; use the Kaggle script above
for PetFinder.my numbers).
