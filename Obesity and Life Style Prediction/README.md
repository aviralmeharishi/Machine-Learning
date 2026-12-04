<div align="center">

# 🍔 Obesity Risk from Lifestyle Habits

**SQL + EDA + classification on 10,310 lifestyle records: how eating, exercise and screen time relate to weight category.**

### 🚀 The rebuilt, deployed version of this project: [BodyScope →](https://github.com/aviralmeharishi/bodyscope-your_ai_health_companion)

</div>

---

## 🧾 The data

10,310 rows × 18 columns (`ObesityDataSet_raw_and_data_sinthetic.csv`): gender, age, height, weight, family history, fried food, vegetables, meals per day, snacking, smoking, water, calorie tracking, physical activity, screen time, alcohol and transport. The target is one of five health conditions, from underweight to severely obese. The column meanings are in [Data Description.md](Data%20Description.md).

## 🛠️ What I did

1. **SQL first:** pushed the CSV into MySQL and cleaned it there with `UPDATE` and `ALTER TABLE`. I fixed inconsistent labels (`normal_Weight` vs `Normal_Weight`, 'no' vs 'never'), grouped the obesity levels into 5 classes, and renamed cryptic columns (`FCVC` became `Freq_of_Vegie_Consump`, `NCP` became `no_of_meals`).
2. **EDA in Python:** compared every habit against the health condition. For example, more physical activity goes with less obesity, and frequent snacking goes with being overweight.
3. Filled the missing snacking and transport values with the mode, then encoded everything.
4. **Compared 10 classifiers** on a 70/30 split, and checked random forest with 5- to 15-fold CV.

## 📊 Results, and why they're too good

| Model | Test accuracy |
|---|---|
| SGD Classifier | 0.70 |
| Ridge Classifier | 0.71 |
| Logistic Regression | 0.79 |
| KNN (k=5) | 0.98 |
| Random Forest | 1.00 |
| Decision Tree | 1.00 |

> [!WARNING]
> **These near-perfect scores are leakage, not skill.** Two things inflate them:
> 1. **Height and weight are inputs**, and the target is basically BMI category, so the model just re-derives BMI.
> 2. **7,367 of the 10,310 rows are duplicates.** With a random split, most test rows also appear in the training data.
>
> I fixed both in **[BodyScope](https://github.com/aviralmeharishi/bodyscope-your_ai_health_companion)**: it removes duplicates before the split, predicts from habits only (no height or weight), and uses monotonic constraints so the advice makes sense. The honest score there is **0.85 accuracy / 0.91 AUC**.

This notebook is kept as the original exploration: the SQL work and the habit-by-habit EDA are still useful.

## 🚀 Run it

The notebook cleans the data in MySQL. Create an empty database called `Obesity` (the notebook pushes the CSV into it), set your password as an environment variable, and run the notebook:

```bash
export MYSQL_PASSWORD=your_password
pip install pandas numpy matplotlib seaborn scipy scikit-learn sqlalchemy mysql-connector-python shap
```
