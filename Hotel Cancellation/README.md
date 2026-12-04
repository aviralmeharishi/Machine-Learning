<div align="center">

# 🏨 Hotel Booking Cancellation: INN Hotels

**Predicting which bookings will be cancelled, trained on 18 months of past bookings and tested on the next 3 months.**

</div>

---

## ❓ The problem

INN Hotels loses about **1 in 3 bookings** to cancellations. If the hotel can spot risky bookings early, it can overbook smartly, ask for deposits, or follow up with the guest.

## 🧾 The data

| File | Period | Bookings | Cancelled |
|---|---|---|---|
| `INNHotelsGroup_pastdata.csv` (train) | Jan 2021 – Jun 2022 | 27,093 | 32.7% |
| `INNHotelsGroup_newdata.csv` (test) | Jul 2022 – Sep 2022 | 3,583 | 33.5% |

Testing on **later** bookings is the honest setup: it's exactly how the model would be used in real life. The column meanings are in [Data Description.md](Data%20Description.md).

## ✨ What drives cancellations

| Factor | Cancellation rate |
|---|---|
| ⏳ Booked 0–30 days ahead | 15% |
| ⏳ Booked more than 180 days ahead | **76%** |
| 🙋 No special requests | 42% |
| 🙋 2 special requests | 13% |
| 🚗 Asked for a parking space | **8%** (vs 33% without) |
| 🌐 Online vs offline booking | 34% vs 30% |

Guests who ask for something (parking, special requests) are invested in the stay. Bookings made far in advance are the riskiest.

## 🛠️ What I did

1. Removed one extreme price outlier and split the arrival date into weekday, month and day.
2. Applied a Yeo-Johnson transform to the skewed lead time and price.
3. Compared 11 models: logistic regression, Naive Bayes, decision trees, random forest, AdaBoost, XGBoost, voting and stacking. Checked their stability with K-fold CV.

## 📊 Results (test set: the 3,583 newer bookings)

| Model | Accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| Logistic Regression | 0.72 | 0.56 | 0.78 | 0.65 |
| Decision Tree (depth 5) | 0.84 | 0.79 | 0.70 | 0.74 |
| Random Forest | 0.85 | 0.87 | 0.65 | 0.74 |
| XGBoost (lr 0.05, depth 5) | 0.85 | 0.82 | 0.71 | 0.76 |
| **Soft Voting (DT + XGB)** | **0.85** | **0.80** | **0.72** | **0.76** |
| XGBoost, heavily tuned (lr 0.7, depth 9) | 0.75 | 0.60 | 0.76 | 0.67 |

> [!IMPORTANT]
> **A lesson in overfitting:** the heavily tuned XGBoost scored an F1 of **0.95** in cross-validation on the past bookings, but only **0.67** on the newer ones. The simpler XGBoost and the voting model hold up much better on future data, so either is the better choice to deploy.

## 🚀 Run it

```bash
pip install pandas numpy matplotlib seaborn scikit-learn xgboost
```

Open `Hotel Cancellation Case Study.ipynb`. Both CSV files are in this folder. For a quick prediction, the notebook builds a one-booking table with the same columns as the training data and passes it to `final_model.predict`.
