<div align="center">

# 🧠 Depression Prediction from a Lifestyle Survey

**Can survey answers about pressure, sleep, diet and money flag who might be struggling? A classifier built on 2,556 responses.**

</div>

---

## 🧾 The data

2,556 survey responses from students and working professionals (`final_depression_dataset_1.csv`), covering age, gender, degree, CGPA, work or academic pressure, job or study satisfaction, sleep, diet, financial stress, family history and work/study hours. **17.8%** of the respondents report depression. The column meanings are in [Data Description.md](Data%20Description.md).

For the exploratory side of this dataset, see the [EDA version](https://github.com/aviralmeharishi/Data-Explorations/tree/main/Depression).

## 🛠️ What I did

1. **Merged the student and working-professional questions:** academic pressure and work pressure became one column, and so did study and job satisfaction. That way every row has the same features.
2. **Dropped noise:** the profession column has missing values, and a chi-square test showed it has no link to depression. City was dropped too.
3. **Grouped 27 degrees** into schooling, undergraduate, postgraduate and PhD.
4. Encoded the ordered answers (sleep, diet) in order, scaled the features, and made an 80/20 stratified split.
5. **Compared 10 models.**

## 📊 Results (test set, 512 people, 91 with depression)

| Model | Accuracy | Cohen's κ | Missed cases (of 91) |
|---|---|---|---|
| Naive Bayes | 0.83 | 0.45 | 36 |
| Decision Tree | 0.92 | 0.70 | 26 |
| Random Forest | 0.96 | 0.84 | 18 |
| Logistic Regression | 0.98 | 0.93 | 6 |
| **AdaBoost** | **0.99** | **0.95** | **6** |

**What the model leans on most:** age (22%), work/academic pressure (16%), past suicidal thoughts (12%) and job/study satisfaction (12%).

> [!NOTE]
> Scores this high usually mean very clean, likely synthetic, survey data. Real-world answers are far noisier. This is a learning project, **not a screening or diagnostic tool**.

## 🔭 What I'd improve next

- In the degree encoding, `PhD` is mapped to 0, the same as schooling. It should get its own level (3).
- Report recall on the depression class as the main score, since missing a case costs more than a false alarm.
- Check the model on a separate, real-world survey.

## 🚀 Run it

```bash
pip install pandas numpy matplotlib seaborn scipy scikit-learn xgboost
```

Open `Depression case study.ipynb`. The data is in the same folder.

---

<div align="center">

💙 **If you're struggling, please talk to someone.** In India, **Tele-MANAS** is free and open 24×7: call **14416** or **1-800-891-4416**.

</div>
