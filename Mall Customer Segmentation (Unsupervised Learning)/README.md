<div align="center">

# 🛍️ Mall Customer Segmentation

**Grouping 2,141 mall customers by income and spending, so the marketing team knows whom to target and how.**

</div>

---

## 🧾 The data

2,141 customers (`Mall_Customers.csv`) with gender, age, annual income (k$) and a spending score from 1 to 100. There are no missing values, no duplicates and no extreme outliers. Column details are in [Data Description.md](Data%20Description.md).

## 🛠️ What I did

1. **EDA** on age, income and spending, overall and by gender.
2. **Clustered on income and spending score** (standardised), since those two describe buying behaviour.
3. **KMeans:** used an elbow plot and silhouette plots for k = 2 to 15 to choose **k = 4**.
4. **Agglomerative clustering** for comparison: tried ward, single, complete and centroid linkage, and checked them with the cophenetic correlation.
5. **Picked KMeans**, since it had the better silhouette score (**0.40** vs 0.32).

## 📊 The four segments

| Segment | Customers | Avg income | Avg spending score | What to do |
|---|---|---|---|---|
| 💎 High income, high spend | 517 | $84.9k | 76 | Keep them happy: loyalty perks, premium launches |
| 🎯 **High income, low spend** | **589** | **$81.7k** | **26** | **The main target:** they can afford more but don't spend. Use personalised offers and experiences |
| 🛒 Low income, high spend | 559 | $33.7k | 74 | Value deals and bundles, while watching over-spending |
| 🪙 Low income, low spend | 476 | $29.7k | 25 | Budget promotions only |

Age is almost the same (about 49–51) in every segment, so income and spending, not age, are what tell these customers apart.

## 🚀 Run it

```bash
pip install pandas numpy matplotlib seaborn scipy scikit-learn yellowbrick
```

Open `Mall Customers Analysis.ipynb`. The data is in the same folder.
