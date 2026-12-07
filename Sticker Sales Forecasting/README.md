<div align="center">

# 🏷️ Sticker Sales Forecasting

**Kaggle Playground Series, Season 5 Episode 1: forecast daily sticker sales for every country, store and product.**

</div>

---

## 🧾 The data

230,130 daily sales rows from 2010–2016 (the test period is 2017 onwards). Column details and the blank `num_sold` rows are explained in [Data Description.md](Data%20Description.md):

| Column | What it is |
|---|---|
| `date` | day of sale |
| `country` | Canada, Finland, Italy, Kenya, Norway, Singapore |
| `store` | Discount Stickers, Stickers for Less, Premium Sticker Mart |
| `product` | Holographic Goose, Kaggle, Kaggle Tiers, Kerneler, Kerneler Dark Mode |
| `num_sold` | units sold (the target; 8,871 values missing) |

## ✨ What the EDA showed

- **Norway** sells the most and **Kenya** the least.
- **Premium Sticker Mart** has the highest sales, and **Discount Stickers** the lowest.
- **Kaggle** stickers sell best, and **Holographic Goose** sells worst.

## 🛠️ What I did

1. Filled the missing `num_sold` values.
2. Split `date` into year, month and day, and label-encoded country, store and product.
3. Compared 12 regressors, scored with **MAPE** (the competition metric). A decision tree with Poisson loss did best, which suits count data like units sold.

## 📊 Results (validation set, 46,026 rows, MAPE: lower is better)

| Model | MAPE |
|---|---|
| Linear Regression | 8.51 |
| Gradient Boosting | 1.59 |
| LightGBM (tuned) | 0.46 |
| Random Forest | 0.34 |
| **Decision Tree (Poisson)** | **0.33** |

## 🔭 What I'd improve next

- **Validate on time:** the split was random, so the model saw days on both sides of each validation day. Validating on the last year instead would match the real task of forecasting 2017 and give a more honest score.
- **Fill missing sales by group:** the fill loop goes through every country × store × product, but writes the overall median each time. Using each group's own median would be more accurate.
- **Add calendar features**, such as day of week and holidays, which drive daily sales.

## 🚀 Run it

1. `train.csv` and `test.csv` are in this folder. Download `sample_submission.csv` from the [competition page](https://www.kaggle.com/competitions/playground-series-s5e1/data) if you want to write a submission file.
2. Run `Sticker Sales Forecasting.ipynb`.

```bash
pip install pandas numpy matplotlib seaborn scikit-learn xgboost lightgbm catboost
```

See [Disclaimer.md](Disclaimer.md) for data credits.
