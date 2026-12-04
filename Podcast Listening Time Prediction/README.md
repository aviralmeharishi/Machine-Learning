<div align="center">

# 🎙️ Podcast Listening Time Prediction

**Kaggle Playground Series, Season 5 Episode 4: how many minutes will people listen to an episode?**

</div>

---

## 🧾 The data

750,000 training episodes and 250,000 test episodes. Each has the podcast name, title, genre, episode length, host and guest popularity, publication day and time, number of ads and episode sentiment. The target is listening time in minutes, which averages about 45. The column meanings are in [Data Description.md](Data%20Description.md).

## 🛠️ What I did

1. **EDA:** episode length goes hand in hand with listening time, while more ads mean slightly less listening.
2. **Missing values:** filled episode length, guest popularity and number of ads.
3. **ANOVA tests:** every categorical column (genre, day, time, sentiment and so on) has a significant link with listening time, so all of them were kept.
4. **Compared 9 regressors** on an 80/20 split, scored with RMSE (the competition metric). Then I tuned XGBoost and trained it on all the data for the submission.

## 📊 Results (validation set, 1.5 lakh episodes, RMSE in minutes)

| Model | RMSE |
|---|---|
| Decision Tree | 18.05 |
| KNN | 14.48 |
| Linear Regression | 13.38 |
| Gradient Boosting | 13.19 |
| LightGBM (tuned) | 12.97 |
| Random Forest | 12.73 |
| **XGBoost (tuned)** | **12.68** |

The tuned XGBoost is off by about **12.7 minutes** on an average listen of about 45 minutes. Most of the signal comes from episode length: how long an episode runs largely sets how long people can listen to it.

## 🚀 Run it

1. Download `train.csv` and `sample_submission.csv` from the [competition page](https://www.kaggle.com/competitions/playground-series-s5e4/data). They aren't included in this repo; `test.csv` is already here.
2. Put them next to the notebook and run it.

```bash
pip install pandas numpy matplotlib seaborn scipy scikit-learn xgboost lightgbm catboost
```

See [Disclaimer.md](Disclaimer.md) for data credits.
