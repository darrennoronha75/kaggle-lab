# kaggle-lab

My Kaggle practice notebooks. Each folder is one lab, built on a Getting Started competition and named after its Kaggle slug (the last part of the competition URL).

| Lab | Type | What I practised | Validation score | Public score | Status |
|---|---|---|---|---|---|
| [Titanic](titanic/) | Classification | Submission cycle, baselines | - | - | To do |
| [House Prices](house-prices-advanced-regression-techniques/) | Regression | Cross-validation, log target | - | - | To do |
| [Store Sales](store-sales-time-series-forecasting/) | Time series | Time-based validation | - | - | To do |

Labs are for learning, not ranking. Live competitions are kept in a separate repo.

## Run it

Needs Python 3.11 or later.

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
kaggle auth login
python lab.py data titanic
jupyter lab
```

Accept each competition's rules on its Kaggle page before you download the data.
