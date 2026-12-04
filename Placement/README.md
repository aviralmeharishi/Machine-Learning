<div align="center">

# 🎓 Placement Prediction

**Will a student get placed? A classifier built on 10,000 student records, with CGPA, internships, projects, aptitude scores and soft skills as inputs.**

</div>

---

## 🧾 The data

10,000 students × 12 columns (`placementdata.csv`): CGPA, internships, projects, workshops and certifications, aptitude test score, soft-skills rating, extracurriculars, placement training, and SSC and HSC marks. **42%** of the students got placed. The column meanings are in [Data Description.md](Data%20Description.md).

## ✨ What the EDA showed

- 📚 **Placement training** is the biggest lever: **52%** of trained students got placed, against **16%** without training.
- 🎯 **CGPA** matters a lot: 18% get placed below 7, and **70%** above 8.
- 💼 Students with 2 internships get placed about twice as often as those with 0 or 1.
- There are no outliers or missing values. 72 duplicate rows were removed.

## 🛠️ What I did

1. Encoded the yes/no columns, scaled the features, and made an 80/20 split.
2. **Compared 11 classifiers**, from logistic regression to CatBoost.
3. **Tuned Bernoulli Naive Bayes** with a grid search on recall. Missing a student who would get placed is the costlier mistake, so recall came first.

## 📊 Results (test set, 1,986 students)

| Model | Accuracy | Recall | F1 | Cohen's κ |
|---|---|---|---|---|
| Decision Tree | 0.71 | 0.64 | 0.65 | 0.40 |
| Random Forest | 0.79 | 0.72 | 0.74 | 0.56 |
| Logistic Regression | 0.80 | 0.77 | 0.76 | 0.59 |
| Gradient Boosting | 0.80 | 0.74 | 0.76 | 0.59 |
| LightGBM | 0.80 | 0.74 | 0.76 | 0.59 |
| **Bernoulli NB (tuned)** | **0.80** | **0.80** | **0.77** | **0.60** |

A simple, tuned Naive Bayes matched the boosted trees and had the best recall. With clean, mostly linear signals like CGPA and training, the extra complexity doesn't pay off.

## 🚀 Run it

```bash
pip install pandas numpy matplotlib seaborn scikit-learn xgboost lightgbm catboost
```

Open `Placement Data.ipynb`. The data is in the same folder, and the final model is saved as `final_model.pkl` when you run it.
