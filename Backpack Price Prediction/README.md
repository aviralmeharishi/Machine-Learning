<div align="center">

# 🎒 Backpack Price Prediction

**Kaggle Playground Series, Season 5 Episode 2: predict a backpack's price from its brand, material, size and features.**

</div>

---

## 🧾 The data

300,000 training backpacks and 200,000 test backpacks, described by brand, material, size, number of compartments, laptop compartment, waterproofing, style, colour and weight capacity. The target is price ($15–$150, averaging $81). The column meanings are in [Data Description.md](Data%20Description.md).

## 🛠️ What I did

1. **EDA** on every feature against price.
2. Filled the missing weight capacity values with the mean, and encoded the categories.
3. Reduced the features to 5 principal components with **PCA**.
4. **Compared 9 regressors** on an 80/20 split, tuned XGBoost with a randomized search, then tried a voting ensemble.

## 📊 Results (validation set, 60,000 backpacks, RMSE in $)

| Model | RMSE |
|---|---|
| Decision Tree | 55.74 |
| KNN | 42.79 |
| Linear Regression | 39.03 |
| Voting Ensemble | 39.01 |
| **XGBoost (tuned)** | **39.01** |

> [!IMPORTANT]
> **The honest takeaway:** the prices have a standard deviation of **$39.04**, so even the best model barely beats just guessing the average price. In this synthetic dataset, the listed features carry almost no information about the price.

## 🔭 What I'd try next

- Skip PCA. The features weren't scaled before it, so a few columns dominate the components and the rest of the information gets squeezed out.
- Treat weight capacity as the main numeric signal and engineer features from it, such as rounding and its interactions with brand.
- Validate with K-fold cross-validation, since differences between models are only a few cents.

## 🚀 Run it

`train.csv` and `test.csv` are in this folder. Download `sample_submission.csv` from the [competition page](https://www.kaggle.com/competitions/playground-series-s5e2/data), then run `Backpack Price Prediction.ipynb`.

```bash
pip install pandas numpy matplotlib seaborn scikit-learn xgboost lightgbm catboost
```

See [Disclaimer.md](Disclaimer.md) for data credits.
