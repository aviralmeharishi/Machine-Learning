<div align="center">

# 🛡️ Insurance Premium Prediction

**Kaggle Playground Series, Season 4 Episode 12: predict a customer's insurance premium from 20 personal and policy details.**

</div>

---

## 🧾 The data

1.2 million training rows and 0.8 million test rows of **synthetic** data from Kaggle, covering age, income, dependents, health score, credit score, previous claims, smoking, exercise, policy type and more. The column meanings are in [Data Description.md](Data%20Description.md).

The data is messy on purpose: `Previous Claims` is 30% missing, `Occupation` 30% and `Credit Score` 11%.

## 🛠️ What I did

1. Split `Policy Start Date` into a year column and a month column.
2. Filled the missing values, label-encoded `Occupation` and one-hot encoded the remaining categories.
3. Held back 100,000 rows for validation, then compared linear regression, a decision tree, CatBoost and LightGBM.
4. Trained the final LightGBM on all 1.2 million rows and wrote the submission file.

## 📊 Results (validation set, 100,000 rows)

| Model | R² | RMSE | RMSLE |
|---|---|---|---|
| Linear Regression | 0.003 | 867 | 1.17 |
| Decision Tree (depth 7) | 0.040 | 851 | 1.15 |
| **LightGBM** | **0.048** | **847** | **1.14** |

> [!IMPORTANT]
> **The honest takeaway:** even the best model explains only about 5% of the variation in premiums. In this synthetic data, the features say very little about the premium. Better models only nudge the error down a little. Knowing when a dataset doesn't hold much signal, and saying so, is part of the job.

## 🚀 Run it

1. Download `train.csv`, `test.csv` and `sample_submission.csv` from the [competition page](https://www.kaggle.com/competitions/playground-series-s4e12/data). They're too big to keep in this repo.
2. Put them next to `Insurance Premium.ipynb` and run the notebook.

```bash
pip install pandas numpy matplotlib seaborn scikit-learn catboost lightgbm
```

See [Disclaimer.md](Disclaimer.md) for data credits.
