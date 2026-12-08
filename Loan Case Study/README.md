<div align="center">

# 🏦 Personal Loan Prediction: Thera Bank

**Which depositors are likely to take a personal loan? A classifier that lets the bank aim its campaign at them.**

</div>

---

## ❓ The problem

Thera Bank has many depositors but few borrowers. In last year's campaign, only **9.6%** of the depositors it contacted took a loan. The marketing team wants a model that picks out the likely buyers, so the next campaign costs less and converts more.

## 🧾 The data

5,000 customers × 14 columns (`Data.xlsx`, column details in [Data Description.md](Data%20Description.md)): age, experience, income, family size, credit card spend, education, mortgage, and whether the customer has a securities account, a CD account, online banking or a bank credit card. The target is `Personal Loan` (yes/no).

## 🛠️ What I did

1. **EDA:** distributions, box plots against the target, and chi-square tests to see which categorical columns matter.
2. **Split:** 70/30, stratified, so both parts keep the same 9.6% loan rate.
3. **Compared 13 models:** logistic regression, Naive Bayes, KNN, decision trees, random forest, gradient boosting, XGBoost, LightGBM and CatBoost.
4. **Tuned XGBoost** with a 675-combination grid search (5-fold CV, scored on F1).

## 📊 Results (test set, 1,500 customers)

| Model | Accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| Logistic Regression | 0.943 | 0.78 | 0.57 | 0.66 |
| Random Forest | 0.985 | 0.99 | 0.85 | 0.91 |
| XGBoost | 0.985 | 0.96 | 0.89 | 0.92 |
| **CatBoost** | **0.987** | **0.99** | 0.88 | **0.93** |

- Tree models catch about **9 in 10 real buyers** while almost never flagging a non-buyer.
- Accuracy looks high partly because only 9.6% of customers say yes: a model that always says "no" would already score 0.90. That's why F1 and recall matter more here.
- Tuned XGBoost reached a cross-validated F1 of **0.94**.

## 💡 What drives a loan

From the tuned XGBoost's feature importance: **education (44%)**, **income (22%)** and **family size (17%)** carry most of the weight, followed by credit card spend and having a CD account. ZIP code adds almost nothing.

## 🚀 Run it

```bash
pip install pandas numpy matplotlib seaborn scipy scikit-learn xgboost lightgbm catboost openpyxl
```

Open `Loan Case Study.ipynb`. It reads `Data.xlsx` from the same folder.

> [!NOTE]
> This case study and its data come from my **Great Learning** course.
