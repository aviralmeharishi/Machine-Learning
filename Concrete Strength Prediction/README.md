<div align="center">

# 🏗️ Concrete Compressive Strength Prediction

**Predicting how strong a concrete mix will be from its ingredients and curing age, before it is poured and tested.**

</div>

---

## ❓ The problem

Testing concrete strength means casting samples and waiting days or weeks for them to cure. A model that predicts strength from the recipe lets engineers try out mixes on paper first.

## 🧾 The data

The UCI [Concrete Compressive Strength](https://archive.ics.uci.edu/dataset/165/concrete+compressive+strength) dataset: 1,030 mixes (1,005 after removing duplicates). The inputs are cement, blast furnace slag, fly ash, water, superplasticizer, coarse aggregate, fine aggregate (all in kg/m³) and age in days. The target is compressive strength in MPa.

## 🛠️ What I did

1. **Cleaned** the data and removed 25 duplicate mixes.
2. **Fixed multicollinearity:** water and the two aggregates had VIFs of 70–85. I dropped the aggregates and combined water and cement into a single **water-to-cement ratio**, the number engineers already use. After that, every VIF is under 6.
3. **Compared models** on an 80/20 split: linear regression, Lasso and ElasticNet with grid search, a decision tree, and XGBoost.

## 📊 Results (test set, 201 mixes)

| Model | R² | RMSE (MPa) | MAE (MPa) |
|---|---|---|---|
| Linear Regression | 0.72 | 8.58 | 6.69 |
| Lasso | 0.72 | – | – |
| Decision Tree (depth 5) | 0.77 | 7.73 | 6.06 |
| **XGBoost** | **0.94** | **4.08** | **2.85** |

XGBoost predicts strength to within about **4 MPa** on average. The relationship between ingredients and strength isn't a straight line, and age in particular has a strongly curved effect, which is why the tree-based booster does so much better than the linear models.

## 🚀 Run it

1. Download `Concrete_Data.xls` from the [UCI page](https://archive.ics.uci.edu/dataset/165/concrete+compressive+strength) and put it next to the notebook.
2. Install the packages:
   ```bash
   pip install pandas numpy matplotlib seaborn scikit-learn statsmodels xgboost xlrd
   ```
3. Run `Concrete_Compressive_Strength.ipynb`.
