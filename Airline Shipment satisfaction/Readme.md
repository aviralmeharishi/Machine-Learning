
<div align="center">

# ✈️ Airline Passenger Satisfaction Prediction

### Kaggle Playground Series · Season 6 · Episode 10

**Predict whether a passenger will be satisfied, using demographics, flight details and 13 service ratings.**

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/scikit--learn-ML-F7931E?logo=scikitlearn&logoColor=white)
![CatBoost](https://img.shields.io/badge/Best%20model-CatBoost-FFCC00)
![Metric](https://img.shields.io/badge/ROC--AUC-0.9581-brightgreen)
![Rows](https://img.shields.io/badge/Train%20rows-699,635-blue)
![Status](https://img.shields.io/badge/Status-Complete-success)

</div>

---

## 📑 Table of Contents

1. [Problem Statement](#-problem-statement)
2. [Dataset](#-dataset)
3. [Project Workflow](#-project-workflow)
4. [Exploratory Data Analysis](#-exploratory-data-analysis)
5. [Data Quality & Cleaning](#-data-quality--cleaning)
6. [Statistical Hypothesis Testing](#-statistical-hypothesis-testing)
7. [Preprocessing](#-preprocessing)
8. [Modelling & Results](#-modelling--results)
9. [Final Model & Submission](#-final-model--submission)
10. [Key Takeaways](#-key-takeaways)
11. [How to Run](#-how-to-run)
12. [Author](#-author)

---

## 🎯 Problem Statement

Welcome to the **2026 Kaggle Playground Series**. Like previous playgrounds, this monthly competition gives an approachable dataset for practising machine learning on large-scale tabular data.

| | |
| :--- | :--- |
| **Goal** | Predict airline passenger satisfaction (`satisfaction`: `True` / `False`) from passenger demographics, flight details and 13 service experience ratings |
| **Task type** | Binary classification (tabular, ~700k rows) |
| **Evaluation metric** | Area Under the ROC Curve ([ROC-AUC](https://en.wikipedia.org/wiki/Receiver_operating_characteristic)) between the predicted probability and the observed target |
| **Submission** | For every `id` in the test set, predict a **probability** for `satisfaction`. CSV with a header: `id,satisfaction` |

> Since the metric is ROC-AUC, the final predictions must be probabilities (`predict_proba`), not hard 0/1 labels.

---

## 📦 Dataset

| File | Rows | Columns | Description |
| :--- | ---: | ---: | :--- |
| `train.csv` | 699,635 | 23 | Features + target `satisfaction` |
| `test.csv` | 299,844 | 22 | Features only |
| `sample_submission.csv` | 299,844 | 2 | `id`, `satisfaction` |

### Feature dictionary

| Group | Feature | Type | Notes |
| :--- | :--- | :--- | :--- |
| **Identifier** | `id` | int | Unique per row, used as the index |
| **Passenger** | `Gender` | categorical | Female / Male |
| | `Customer Type` | categorical | Loyal / disloyal |
| | `Age` | numeric | 75 unique values |
| **Flight** | `Type of Travel` | categorical | Business / Personal |
| | `Class` | categorical | Eco / Eco Plus / Business |
| | `Flight Distance` | numeric | 3,474 unique values |
| | `Departure Delay in Minutes` | numeric | Heavily right-skewed |
| | `Arrival Delay in Minutes` | numeric | **292 missing values** in train |
| **Service ratings (0 to 5)** | `Inflight wifi service`, `Departure/Arrival time convenient`, `Ease of Online booking`, `Gate location`, `Food and drink`, `Online boarding`, `Seat comfort`, `Inflight entertainment`, `On-board service`, `Leg room service`, `Baggage handling`, `Checkin service`, `Cleanliness` | ordinal int | `0` means not rated |
| **Target** | `satisfaction` | bool | `False` ≈ 55.6%, `True` ≈ 44.4% |

---

## 🔁 Project Workflow

```mermaid
flowchart LR
    A[Kaggle API<br/>download data] --> B[Load & inspect]
    B --> C[EDA<br/>uni / bi-variate]
    C --> D[Cleaning<br/>duplicates, outliers, nulls]
    D --> E[Hypothesis tests<br/>Kruskal-Wallis, Chi-Squared]
    E --> F[Encoding<br/>& index]
    F --> G[Stratified split<br/>78 / 22]
    G --> H[12 models<br/>compared on ROC-AUC]
    H --> I[CatBoost<br/>fit on full train]
    I --> J[predict_proba<br/>submission.csv]
```

---

## 🔍 Exploratory Data Analysis

### Target balance

The target is reasonably balanced, so no resampling is required.

| `satisfaction` | Share |
| :--- | ---: |
| False (not satisfied) | ~55.6% |
| True (satisfied) | ~44.4% |

### Correlation analysis

<p align="center">
  <img src="images/correlation_heatmap.png" width="85%" alt="Correlation heatmap">
</p>

| Insight | Features | r |
| :--- | :--- | :---: |
| ⚠️ Multicollinearity | Departure Delay ↔ Arrival Delay | **0.96** |
| ⚠️ Multicollinearity | Ease of Online booking ↔ Inflight wifi | 0.72 |
| ⚠️ Multicollinearity | Cleanliness ↔ Seat comfort / Entertainment / Food | 0.68 / 0.67 / 0.66 |
| 🏆 Top driver | **Online boarding** ↔ satisfaction | **0.50** |
| 🏆 2nd driver | Inflight entertainment ↔ satisfaction | 0.40 |
| Moderate drivers | Seat comfort, On-board service, Leg room, Cleanliness | 0.35 / 0.32 / 0.31 / 0.31 |
| 🗑️ Noise | `id` | 0.00 |

### Numeric features: distributions

<p align="center">
  <img src="images/numeric_univariate.png" width="80%" alt="Numeric univariate">
</p>

| Feature | Skewness | Kurtosis | Reading |
| :--- | ---: | ---: | :--- |
| Age | -0.05 | -0.739 | Near symmetric, mild bimodal peaks around 25 and 40 |
| Flight Distance | 1.08 | 0.133 | Mostly short to medium haul (500 to 1,000 miles) |
| Departure Delay | 12.87 | 392.35 | Most flights on time, long extreme tail |
| Arrival Delay | 13.32 | 427.19 | Mirrors departure delay |

### Categorical features: distributions

**Service ratings**

<p align="center">
  <img src="images/categorical_univariate_ratings.png" width="85%" alt="Rating distributions">
</p>

**Remaining categorical features and the target**

<p align="center">
  <img src="images/categorical_univariate_rest.png" width="85%" alt="Remaining categorical distributions">
</p>

| Feature | Split |
| :--- | :--- |
| Gender | Almost perfectly balanced (Male ~351.7k / Female ~348.0k) |
| Customer Type | Loyal ~82% · disloyal ~18% |
| Type of Travel | Business ~71% · Personal ~29% |
| Class | Business ≈ Eco, Eco Plus only ~4% |

### Numeric features vs satisfaction

<p align="center">
  <img src="images/age_distance_vs_target.png" width="95%" alt="Age and distance vs target">
</p>

<p align="center">
  <img src="images/delays_vs_target.png" width="95%" alt="Delays vs target">
</p>

| Feature | Not satisfied (mean) | Satisfied (mean) | Takeaway |
| :--- | ---: | ---: | :--- |
| Age | 36.5 | 42.1 | Ages 40 to 60 are happiest, dissatisfaction peaks near 25 |
| Flight Distance | 1,038 | 1,749 | Long flights are rated better, 500 to 1,000 miles is the unhappy zone |
| Departure Delay (min) | 1.4 | 0.9 | Beyond ~10 min of delay, dissatisfied passengers dominate |
| Arrival Delay (min) | 1.4 | 0.8 | Same pattern as departure delay |

### Who is satisfied? Segment view

<p align="center">
  <img src="images/segment_satisfaction_rates.png" width="95%" alt="Satisfaction by segment">
</p>

| Segment | % satisfied | Passengers |
| :--- | ---: | ---: |
| **Business class** | **72.5%** | 342,212 |
| Eco Plus | 24.2% | 30,019 |
| Eco | 16.8% | 327,404 |
| **Business travel** | **58.4%** | 497,441 |
| Personal travel | 9.7% | 202,194 |
| **Loyal customer** | **49.5%** | 576,990 |
| Disloyal customer | 20.1% | 122,645 |
| Male | 44.9% | 351,683 |
| Female | 43.8% | 347,952 |

### Service ratings vs satisfaction

<p align="center">
  <img src="images/rating_gap.png" width="75%" alt="Rating gap">
</p>

The widest gap between satisfied and unsatisfied passengers is in **Online boarding** (+1.45), followed by **Inflight entertainment** (+1.13) and **Seat comfort** (+1.03). **Departure/Arrival time convenience** barely matters.

**Top drivers, rating by rating**

<table>
  <tr>
    <td><img src="images/sat_by_online_boarding.png" alt="Online boarding"></td>
    <td><img src="images/sat_by_inflight_entertainment.png" alt="Inflight entertainment"></td>
  </tr>
  <tr>
    <td><img src="images/sat_by_seat_comfort.png" alt="Seat comfort"></td>
    <td><img src="images/sat_by_wifi.png" alt="Inflight wifi"></td>
  </tr>
</table>

**Passenger and trip attributes**

<table>
  <tr>
    <td><img src="images/sat_by_class.png" alt="Class"></td>
    <td><img src="images/sat_by_type_of_travel.png" alt="Type of travel"></td>
  </tr>
  <tr>
    <td><img src="images/sat_by_customer_type.png" alt="Customer type"></td>
    <td><img src="images/sat_by_gender.png" alt="Gender"></td>
  </tr>
</table>

<details>
<summary><b>📂 Show the remaining 9 rating charts</b></summary>

<table>
  <tr>
    <td><img src="images/sat_by_dep_arr_time.png" alt="Departure/Arrival time"></td>
    <td><img src="images/sat_by_online_booking.png" alt="Online booking"></td>
  </tr>
  <tr>
    <td><img src="images/sat_by_gate_location.png" alt="Gate location"></td>
    <td><img src="images/sat_by_food_drink.png" alt="Food and drink"></td>
  </tr>
  <tr>
    <td><img src="images/sat_by_onboard_service.png" alt="On-board service"></td>
    <td><img src="images/sat_by_legroom.png" alt="Leg room"></td>
  </tr>
  <tr>
    <td><img src="images/sat_by_baggage.png" alt="Baggage handling"></td>
    <td><img src="images/sat_by_checkin.png" alt="Check-in"></td>
  </tr>
  <tr>
    <td><img src="images/sat_by_cleanliness.png" alt="Cleanliness"></td>
    <td></td>
  </tr>
</table>

</details>

**Feature-wise takeaways**

| Feature | Takeaway |
| :--- | :--- |
| Inflight wifi service | Very good wifi keeps people happy, average wifi annoys them |
| Departure/Arrival time convenient | Timing does not change satisfaction much |
| Ease of Online booking | Smooth booking helps, clunky booking hurts |
| Gate location | Mixed impact, only the top rating stands out |
| Food and drink | Better food leads to higher satisfaction |
| Online boarding | **Huge factor**, bad online boarding usually means unhappy flyers |
| Seat comfort | Satisfaction jumps sharply only at ratings 4 and 5 |
| Inflight entertainment | Good entertainment gives a big jump |
| On-board service | Better staff service clearly boosts satisfaction |
| Leg room service | Ratings 4 to 5 make a major difference |
| Baggage handling | Reliable handling pushes satisfaction up |
| Checkin service | Poor check-in hurts, rating 5 boosts satisfaction |
| Cleanliness | Cleaner flights have happier passengers |
| Gender | Almost identical, gender does not matter |
| Customer Type | Loyal customers are much more satisfied |
| Type of Travel | Most personal travellers are dissatisfied (~90.3%) |
| Class | Business class flyers are by far the happiest |

---

## 🧹 Data Quality & Cleaning

| Check | Result | Action |
| :--- | :--- | :--- |
| Duplicate rows | **0** | None needed |
| Outliers | Present mainly in the time / delay columns | **Kept**, they are realistic operational variation, not entry errors |
| Missing values | `Arrival Delay in Minutes`: **292** (0.04%) | Imputed (see below) |
| Unrated (`0`) ratings | Rare, mostly in pre-flight / digital features | Kept as their own value |

<p align="center">
  <img src="images/outlier_boxplots.png" width="70%" alt="Outlier boxplots">
</p>

**Imputation logic for `Arrival Delay in Minutes`**

1. If `Departure Delay in Minutes == 0`, fill arrival delay with **0**.
2. Otherwise, bucket departure delay into 10-minute bins (`0-10`, `10-20`, ...) and fill with the **median arrival delay of that bucket**.
3. Any leftover nulls fall back to the departure delay value.

---

## 📐 Statistical Hypothesis Testing

Features were tested against the target using a workflow that depends on data type (significance level α = 0.05).

| Feature type | Method |
| :--- | :--- |
| Numeric vs target | Normality and Levene (equal variance) checks, then **ANOVA** if both hold, else **Kruskal-Wallis** |
| Categorical vs target | **Chi-Squared** test of independence (Fisher's exact for 2×2 tables with expected counts < 5), plus **Cramér's V** for effect size |

### Numeric features (Kruskal-Wallis)

| Feature | Test | p-value | Relevant |
| :--- | :--- | ---: | :---: |
| Age | Kruskal-Wallis | 0.0 | ✅ |
| Flight Distance | Kruskal-Wallis | 0.0 | ✅ |
| Departure Delay in Minutes | Kruskal-Wallis | 3.88e-132 | ✅ |
| Arrival Delay in Minutes | Kruskal-Wallis | 0.0 | ✅ |

### Categorical / ordinal features (Chi-Squared)

<p align="center">
  <img src="images/cramers_v.png" width="75%" alt="Cramér's V">
</p>

| Feature | Cramér's V | Strength |
| :--- | ---: | :--- |
| Online boarding | **0.654** | 🔥 Strong |
| Class | **0.556** | 🔥 Strong |
| Inflight wifi service | 0.470 | Moderate to strong |
| Inflight entertainment | 0.460 | Moderate to strong |
| Type of Travel | 0.444 | Moderate to strong |
| Seat comfort | 0.439 | Moderate to strong |
| Leg room service | 0.360 | Moderate |
| On-board service | 0.360 | Moderate |
| Cleanliness | 0.350 | Moderate |
| Ease of Online booking | 0.317 | Moderate |
| Baggage handling | 0.298 | Moderate |
| Checkin service | 0.266 | Weak to moderate |
| Food and drink | 0.233 | Weak to moderate |
| Customer Type | 0.225 | Weak to moderate |
| Gate location | 0.188 | Weak |
| Departure/Arrival time convenient | 0.066 | Very weak |
| Gender | 0.011 | Negligible |

> With ~700k rows, **every** feature is statistically significant (p ≪ 0.05). Cramér's V (effect size) is what separates useful features from noise. `Gender` and `Departure/Arrival time convenient` are the weakest.

---

## 🛠️ Preprocessing

| Column | Treatment |
| :--- | :--- |
| `id` | Set as index (all values unique) |
| `Gender` | One-hot encoding with `drop_first=True` |
| `Customer Type` | Label mapped: Loyal → 1, disloyal → 2 |
| `Class` | Ordinal mapped: Eco → 0, Eco Plus → 1, Business → 2 |
| `Type of Travel` | Binary mapped: Personal → 0, Business → 1 |
| `satisfaction` | Boolean cast to int (0/1) |

**Train / validation split:** stratified, `test_size = 0.22`, `random_state = 9`

| Set | Shape |
| :--- | :--- |
| `x_train` | (545,715, 21) |
| `x_test` | (153,920, 21) |

---

## 🤖 Modelling & Results

Twelve classifiers were trained on the same split and compared with ROC-AUC, accuracy, precision, recall, F1 and Cohen's Kappa.

### Leaderboard (hold-out set)

| Rank | Model | ROC-AUC | Accuracy | Precision | Recall | F1 | Kappa |
| :---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 🥇 | **CatBoost** | **0.9581** | 0.9263 | 0.9264 | 0.9241 | 0.9251 | 0.8503 |
| 🥈 | XGBoost | 0.9575 | 0.9257 | 0.9259 | 0.9235 | 0.9246 | 0.8492 |
| 🥉 | LightGBM | 0.9572 | 0.9250 | 0.9252 | 0.9227 | 0.9238 | 0.8477 |
| 4 | Random Forest | 0.9539 | 0.9243 | 0.9245 | 0.9220 | 0.9231 | 0.8463 |
| 5 | Gradient Boosting | 0.9528 | 0.9140 | 0.9138 | 0.9118 | 0.9127 | 0.8254 |
| 6 | AdaBoost | 0.9400 | 0.8926 | 0.8914 | 0.8908 | 0.8911 | 0.7822 |
| 7 | K-Nearest Neighbors (k=7) | 0.9118 | 0.8622 | 0.8622 | 0.8579 | 0.8596 | 0.7194 |
| 8 | Gaussian NB | 0.9092 | 0.8640 | 0.8633 | 0.8606 | 0.8617 | 0.7235 |
| 9 | Logistic Regression | 0.8947 | 0.8420 | 0.8398 | 0.8404 | 0.8401 | 0.6802 |
| 10 | Decision Tree | 0.8643 | 0.8657 | 0.8638 | 0.8643 | 0.8640 | 0.7281 |
| 11 | Bernoulli NB | 0.8116 | 0.7767 | 0.7784 | 0.7818 | 0.7763 | 0.5548 |
| 12 | Multinomial NB | 0.6580 | 0.6549 | 0.6495 | 0.6459 | 0.6467 | 0.2945 |

<small>Precision, recall and F1 are macro-averaged.</small>

<p align="center">
  <img src="images/model_comparison_auc.png" width="75%" alt="Model comparison ROC-AUC">
</p>

<p align="center">
  <img src="images/top_models_metrics.png" width="75%" alt="Top models multi-metric">
</p>

### Best model: CatBoost

<table>
  <tr>
    <td align="center"><b>Confusion matrix</b><br><img src="images/catboost_confusion_matrix.png" alt="CatBoost confusion matrix"></td>
    <td align="center"><b>ROC curve</b><br><img src="images/roc_catboost.png" alt="CatBoost ROC curve"></td>
  </tr>
</table>

| Class | Precision | Recall | F1 | Support |
| :--- | ---: | ---: | ---: | ---: |
| 0 (not satisfied) | 0.93 | 0.94 | 0.93 | 85,645 |
| 1 (satisfied) | 0.93 | 0.90 | 0.92 | 68,275 |
| **Accuracy** | | | **0.93** | 153,920 |

**ROC-AUC = 0.9581 · Cohen's Kappa = 0.85**

<details>
<summary><b>📂 ROC curves of all other models</b></summary>

<table>
  <tr>
    <td><img src="images/roc_xgboost.png" alt="XGBoost"></td>
    <td><img src="images/roc_lightgbm.png" alt="LightGBM"></td>
  </tr>
  <tr>
    <td><img src="images/roc_random_forest.png" alt="Random Forest"></td>
    <td><img src="images/roc_gradient_boosting.png" alt="Gradient Boosting"></td>
  </tr>
  <tr>
    <td><img src="images/roc_adaboost.png" alt="AdaBoost"></td>
    <td><img src="images/roc_knn.png" alt="KNN"></td>
  </tr>
  <tr>
    <td><img src="images/roc_gaussian_nb.png" alt="Gaussian NB"></td>
    <td><img src="images/roc_logreg.png" alt="Logistic Regression"></td>
  </tr>
  <tr>
    <td><img src="images/roc_decision_tree.png" alt="Decision Tree"></td>
    <td><img src="images/roc_bernoulli_nb.png" alt="Bernoulli NB"></td>
  </tr>
  <tr>
    <td><img src="images/roc_multinomial_nb.png" alt="Multinomial NB"></td>
    <td></td>
  </tr>
</table>

</details>

---

## 🏁 Final Model & Submission

1. `CatBoostClassifier()` (default parameters) was re-fitted on the **full training data**.
2. Test-set **probabilities** were generated with `predict_proba(test)[:, 1]`.
3. They were written into `sample_submission.csv` format and saved as `submission_b.csv`.

```python
final_model = CatBoostClassifier()
final_model.fit(x, y)

predictions = final_model.predict_proba(test)[:, 1]
samp['satisfaction'] = predictions
samp.to_csv("submission_b.csv", index=False)
```

---

## 💡 Key Takeaways

- 🏆 **Gradient-boosted trees dominate**: CatBoost, XGBoost and LightGBM all land within 0.001 ROC-AUC of each other (0.957 to 0.958), far ahead of linear and Naive Bayes models.
- 🧭 **Online boarding is the single biggest lever** (r = 0.50, Cramér's V = 0.65, rating gap +1.45).
- 💺 **Cabin comfort and entertainment come next**: seat comfort, inflight entertainment and legroom separate happy from unhappy flyers.
- 🎟️ **Who flies matters**: Business class (72.5% satisfied) and Business travel (58.4%) vs Eco (16.8%) and Personal travel (9.7%).
- ⏱️ **Delays hurt after ~10 minutes**, but the two delay columns are 0.96 correlated, so they carry nearly the same information.
- 🚻 **Gender is irrelevant** (Cramér's V = 0.011).
- 📈 **Next steps**: hyper-parameter tuning with early stopping, k-fold cross-validation, feature engineering (rating aggregates, delay difference) and blending the top boosters.

---

## ⚙️ How to Run

```bash
# 1. Install dependencies
pip install pandas numpy seaborn matplotlib scipy scikit-learn xgboost lightgbm catboost kaggle

# 2. Configure the Kaggle API (kaggle.json in ~/.kaggle) and accept the competition rules
kaggle competitions download -c playground-series-s6e10

# 3. Run the notebook
jupyter notebook Airline_Satisfaction.ipynb
```

> The notebook imports a personal helper module, `MyHelpers` (`rowcols`, `num_cat_relevance`, `cat_cat_relevance`, `train_test`). Keep `MyHelpers.py` next to the notebook.

### Repository structure

```
.
├── Airline_Satisfaction.ipynb   # full analysis and modelling
├── MyHelpers.py                 # helper functions used by the notebook
├── data/                        # train.csv, test.csv, sample_submission.csv
├── images/                      # charts used in this README
├── submission_b.csv             # final CatBoost submission
└── README.md
```

---

## 👤 Author

**Aviral Meharishi**
GitHub: [@aviralmeharishi](https://github.com/aviralmeharishi)

⭐ If you found this useful, consider giving the repo a star!
