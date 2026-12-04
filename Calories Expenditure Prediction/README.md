<div align="center">

# 🔥 Calorie Expenditure Prediction

**Kaggle Playground Series, Season 5 Episode 5: how many calories did a workout burn, given the person and their heart rate, body temperature and duration?**

</div>

---

## 🧾 The data

750,000 training rows and 250,000 test rows with 7 features: sex, age, height, weight, workout duration, average heart rate and body temperature. The target is calories burned. The column meanings are in [Data Description.md](Data%20Description.md).

## 🛠️ What I did

1. **EDA:** distributions, skewness, regression plots against calories, and a correlation heatmap. Duration, heart rate and body temperature track calories most closely.
2. **Cleaning:** removed 2,841 duplicate rows. There were no missing values, and I kept the few outliers (using a 3-SD whisker).
3. **Compared 9 regressors** on an 80/20 split, scored with **RMSLE**, the competition metric. Predictions are clipped at 0, since calories can't be negative.
4. **Trained CatBoost** on the full training data and wrote the submission file.

## 📊 Results (validation set, ~1.5 lakh rows, RMSLE: lower is better)

| Model | RMSLE |
|---|---|
| Linear Regression | 0.565 |
| AdaBoost | 0.575 |
| Gradient Boosting | 0.131 |
| KNN | 0.099 |
| Decision Tree | 0.086 |
| LightGBM | 0.071 |
| XGBoost | 0.064 |
| Random Forest | 0.064 |
| **CatBoost** | **0.061** |

Linear models are about **9 times worse** than the tree models. Calories burned grows with duration × intensity, an interaction a straight line can't capture.

## 🚀 Run it

1. Download `train.csv` from the [competition page](https://www.kaggle.com/competitions/playground-series-s5e5/data). It isn't included in this repo, but `test.csv` and `sample_submission.csv` are already here.
2. Put it next to `Calories_Expenditure_Prediction.ipynb` and run the notebook.

```bash
pip install pandas numpy matplotlib seaborn scikit-learn xgboost lightgbm catboost
```

See [Disclaimer.md](Disclaimer.md) for data credits.
