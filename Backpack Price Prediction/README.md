<div align="center">

# 🎒 Backpack Price Prediction

### Kaggle Playground Series · Tabular Regression

**Predict the price of a backpack from its brand, material, size, style, features and weight capacity.**

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/scikit--learn-ML-F7931E?logo=scikitlearn&logoColor=white)
![XGBoost](https://img.shields.io/badge/Final%20model-XGBoost-189AB4)
![Metric](https://img.shields.io/badge/Validation%20RMSE-39.0093-brightgreen)
![Rows](https://img.shields.io/badge/Train%20rows-300,000-blue)
![Status](https://img.shields.io/badge/Status-Complete-success)

</div>

---

## 📑 Table of Contents

1. [Problem Statement](#-problem-statement)
2. [Dataset](#-dataset)
3. [Project Workflow](#-project-workflow)
4. [Exploratory Data Analysis](#-exploratory-data-analysis)
5. [Data Quality & Cleaning](#-data-quality--cleaning)
6. [Preprocessing](#-preprocessing)
7. [Modelling & Results](#-modelling--results)
8. [Final Model & Submission](#-final-model--submission)
9. [Key Takeaways](#-key-takeaways)
10. [Notes & Next Steps](#-notes--next-steps)
11. [How to Run](#-how-to-run)
12. [Author](#-author)

---

## 🎯 Problem Statement

This project is part of the **Kaggle Playground Series**, a monthly competition that offers an approachable dataset for practising machine learning on large-scale tabular data.

| | |
| :--- | :--- |
| **Goal** | Predict the **`Price`** of a backpack from its product attributes |
| **Task type** | Supervised **regression** (tabular, 300k training rows) |
| **Evaluation metric** | **RMSE** (Root Mean Squared Error), lower is better |
| **Submission** | For every `id` in the test set, predict a continuous `Price`. CSV with a header: `id,Price` |

---

## 📦 Dataset

| File | Rows | Columns | Description |
| :--- | ---: | ---: | :--- |
| `train.csv` | 300,000 | 11 | Features + target `Price` |
| `test.csv` | 200,000 | 10 | Features only |
| `sample_submission.csv` | 200,000 | 2 | `id`, `Price` |

### Feature dictionary

| Feature | Type | Values |
| :--- | :--- | :--- |
| `id` | int | Unique row identifier, used as the index |
| `Brand` | categorical | Jansport, Under Armour, Nike, Adidas, Puma |
| `Material` | categorical | Leather, Canvas, Nylon, Polyester |
| `Size` | categorical | Small, Medium, Large |
| `Compartments` | numeric | 1 to 10 |
| `Laptop Compartment` | categorical | Yes / No |
| `Waterproof` | categorical | Yes / No |
| `Style` | categorical | Tote, Messenger, Backpack |
| `Color` | categorical | Black, Green, Red, Blue, Gray, Pink |
| `Weight Capacity (kg)` | numeric | Roughly 5 to 30 kg |
| **`Price`** | numeric (target) | Roughly 15 to 150, mean ≈ 81.5 |

---

## 🔁 Project Workflow

```mermaid
flowchart LR
    A[Load data] --> B[EDA<br/>uni / bi-variate]
    B --> C[Cleaning<br/>duplicates, nulls]
    C --> D[Encoding<br/>LabelEncoder]
    D --> E[Mean imputation<br/>Weight Capacity]
    E --> F[PCA<br/>9 to 5 components]
    F --> G[80 / 20 split]
    G --> H[9 regressors<br/>compared on RMSE]
    H --> I[Tuning<br/>RandomizedSearchCV]
    I --> J[Voting ensemble<br/>check]
    J --> K[XGBoost<br/>final fit and submission]
```

---

## 🔍 Exploratory Data Analysis

### Correlation analysis

<p align="center">
  <img src="images/correlation_heatmap.png" width="55%" alt="Correlation heatmap">
</p>

| Pair | r |
| :--- | ---: |
| Weight Capacity ↔ Price | **0.018** |
| `id` ↔ Price | 0.002 |
| Compartments ↔ Price | -0.0001 |
| Compartments ↔ Weight Capacity | 0.0025 |

> 📌 All linear correlations with `Price` are essentially **zero**. The target carries very little linear signal in the numeric features.

### Numeric features: distributions

<p align="center">
  <img src="images/numeric_univariate.png" width="85%" alt="Numeric univariate distributions">
</p>

| Feature | Skewness | Kurtosis | Reading |
| :--- | ---: | ---: | :--- |
| Weight Capacity (kg) | -0.064 | -1.144 | Flat, plateau-like shape between ~7 and 29 kg |
| Price | 0.037 | -1.193 | Almost **uniform** from ~20 to ~140, sharp edges at both ends |

### Categorical features: distributions

<p align="center">
  <img src="images/categorical_univariate.png" width="85%" alt="Categorical distributions">
</p>

### Weight capacity vs price

<p align="center">
  <img src="images/weight_vs_price.png" width="60%" alt="Weight capacity vs price">
</p>

The regression line is almost flat, matching the 0.018 correlation: a heavier weight capacity does not translate into a higher price in any visible way.

### Price by category

<p align="center">
  <img src="images/price_by_category_boxplots.png" width="85%" alt="Price by category boxplots">
</p>

Every box plot looks nearly identical: medians sit at about **80** and the spread runs from roughly 15 to 150 in **every** brand, material, size, compartment count, style and colour. No single category moves the price noticeably.

---

## 🧹 Data Quality & Cleaning

| Check | Result | Action |
| :--- | :--- | :--- |
| Duplicate rows | **0** | None needed |
| Missing values (train) | 8 columns affected (see chart) | Categorical NaNs went through LabelEncoder, `Weight Capacity` was imputed |
| Missing values (test) | `Weight Capacity`: **77** | Imputed with the **train** mean |

<p align="center">
  <img src="images/missing_values.png" width="70%" alt="Missing values">
</p>

| Column (train) | Missing | Share |
| :--- | ---: | ---: |
| Color | 9,950 | 3.32% |
| Brand | 9,705 | 3.24% |
| Material | 8,347 | 2.78% |
| Style | 7,970 | 2.66% |
| Laptop Compartment | 7,444 | 2.48% |
| Waterproof | 7,050 | 2.35% |
| Size | 6,595 | 2.20% |
| Weight Capacity (kg) | 138 | 0.05% |
| `Compartments`, `Price` | 0 | 0% |

---

## 🛠️ Preprocessing

| Step | Treatment |
| :--- | :--- |
| Index | `id` set as the index for train and test |
| Encoding | `LabelEncoder` on `Brand`, `Material`, `Size`, `Laptop Compartment`, `Waterproof`, `Style`, `Color` |
| Renaming | `Laptop Compartment` → `Laptop_Compartment`, `Weight Capacity (kg)` → `Weight_Capacity` |
| Imputation | `SimpleImputer(strategy="mean")` on `Weight_Capacity`, fitted on train and applied to test |
| Dimensionality reduction | **PCA**: 9 features → **5 components** (`Magic1` to `Magic5`), keeping **96.9%** of the variance |
| Split | `train_test_split`, `test_size = 0.2`, `random_state = 5` |

<p align="center">
  <img src="images/pca_variance.png" width="70%" alt="PCA explained variance">
</p>

| Component | Explained variance | Cumulative |
| :--- | ---: | ---: |
| 1 | 73.79% | 73.79% |
| 2 | 12.71% | 86.50% |
| 3 | 4.82% | 91.32% |
| 4 | 3.44% | 94.76% |
| **5** | **2.11%** | **96.87%** |
| 6 | 1.13% | 97.99% |
| 7 | 1.10% | 99.10% |
| 8 | 0.46% | 99.56% |
| 9 | 0.44% | 100.00% |

| Set | Shape |
| :--- | :--- |
| `x_train` | (240,000, 5) |
| `x_val` | (60,000, 5) |

---

## 🤖 Modelling & Results

Nine regressors were trained on the same split and compared by validation **RMSE**.

### Model leaderboard

| Rank | Model | Validation RMSE |
| :---: | :--- | ---: |
| 🥇 | **XGBoost** (`lr=0.1, max_depth=2, n_estimators=200`) | **39.0093** |
| 🥈 | Voting Regressor (LGBM + Ada + GB + Linear + XGB) | 39.0126 |
| 🥉 | Gradient Boosting | 39.0133 |
| 4 | AdaBoost | 39.0191 |
| 5 | Linear Regression | 39.0266 |
| 6 | LightGBM | 39.0280 |
| 7 | CatBoost (default, 1000 iterations) | 39.0814 |
| 8 | XGBoost (default) | 39.1295 |
| 9 | Bagging Regressor | 42.1364 |
| 10 | K-Nearest Neighbors | 42.7915 |
| 11 | Decision Tree | 55.7365 |

<p align="center">
  <img src="images/model_comparison_rmse.png" width="95%" alt="Model comparison RMSE">
</p>

### Hyper-parameter tuning

`RandomizedSearchCV` on XGBoost (10 candidates × 5 folds = 50 fits, scoring `neg_root_mean_squared_error`, early stopping of 50 rounds).

| Parameter | Search space | Best |
| :--- | :--- | :---: |
| `n_estimators` | 300, 500, 700 | 500 |
| `max_depth` | 3, 4, 5, 6 | 3 |
| `learning_rate` | 0.01, 0.02, 0.05 | 0.02 |
| `subsample` | 0.7, 0.8, 0.9 | 0.8 |
| `colsample_bytree` | 0.7, 0.8, 0.9 | 0.9 |
| `min_child_weight` | 1, 3, 5 | 1 |

Best CV score: **RMSE 39.0204**. A hand-set shallow XGBoost (`max_depth=2`, `learning_rate=0.1`, `n_estimators=200`) did slightly better on the validation set (**39.0093**) and was chosen.

---

## 🏁 Final Model & Submission

1. `XGBRegressor(learning_rate=0.1, max_depth=2, n_estimators=200)` was fitted on the full training data.
2. Predictions on the test set were written into `sample_submission.csv` format (`id, Price`).

```python
final_model = XGBRegressor(learning_rate=0.1, max_depth=2, n_estimators=200)
final_model.fit(x, y)

pred = final_model.predict(test_data)
samp['Price'] = pred
samp.to_csv('sample_submission.csv', index=False)
```

---

## 💡 Key Takeaways

- 📉 **Every decent model lands at RMSE ≈ 39.0.** Linear Regression (39.03) and the tuned XGBoost (39.01) are separated by only 0.017.
- 🎲 **The target is almost uniform** between roughly 15 and 150. For such a distribution, a constant prediction at the mean already gives an RMSE of about 39, so the models are sitting very close to that baseline.
- 🔗 **No feature is strongly related to `Price`**: correlations are at most 0.018 and the box plots of all categories are nearly identical.
- 🌳 **Simple beats complex**: a shallow tree depth (2) worked best, while the fully grown Decision Tree (55.74) overfits badly.
- 🤝 **The Voting ensemble did not help** (39.0126 vs 39.0093 for a single XGBoost).

---

## 🧭 Notes & Next Steps

Ideas that could squeeze out more signal:

- **Encoding:** `LabelEncoder` assigns arbitrary integer codes, so ordering has no meaning. Target encoding, one-hot encoding or native categorical support (CatBoost, LightGBM) usually works better on features like `Brand` or `Color`. Fit the encoder on train and reuse the same mapping on test.
- **Missing categories:** the missing `Brand`/`Color`/... values can be kept as an explicit `"Unknown"` category instead of being merged by the encoder.
- **PCA:** PCA works on numeric variance, and label-encoded categories are not really numeric. Training the final model on the 9 encoded features directly (as done for the submission) or on proper encodings is more reliable than validating on PCA components.
- **Same pipeline for validation and submission:** the models were validated on the 5 PCA components but the final model was trained on the 9 raw encoded features. Keeping both identical makes the validation score trustworthy.
- **Feature engineering:** interactions such as `Weight_Capacity × Size` or bins of weight capacity, and k-fold cross-validation instead of a single split.

---

## ⚙️ How to Run

```bash
# 1. Install dependencies
pip install pandas numpy seaborn matplotlib scikit-learn xgboost lightgbm catboost

# 2. Put train.csv, test.csv and sample_submission.csv next to the notebook
#    (download from the Kaggle competition page)

# 3. Run the notebook
jupyter notebook Backpack_Price_Prediction.ipynb
```

### Repository structure

```
.
├── Backpack_Price_Prediction.ipynb   # full analysis and modelling
├── train.csv / test.csv              # competition data
├── images/                           # charts used in this README
├── sample_submission.csv             # final predictions (id, Price)
└── README.md
```

---

## 👤 Author

**Aviral Meharishi**
GitHub: [@aviralmeharishi](https://github.com/aviralmeharishi)

⭐ If you found this useful, consider giving the repo a star!
