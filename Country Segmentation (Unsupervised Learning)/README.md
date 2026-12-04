<div align="center">

# 🌍 Which Countries Need Aid Most? Clustering 167 Countries

**HELP International has $10 million to spend. Group countries by health and economic indicators so the money reaches those in direst need.**

</div>

---

## 🧾 The data

167 countries × 9 indicators (`Country-data.csv`): child mortality, exports, health spending, imports, income per person, inflation, life expectancy, fertility and GDP per capita.

## 🛠️ What I did

1. **Capped outliers** at 2 × IQR, so a few very rich or very poor countries don't pull the clusters around, and **standardised** every indicator.
2. **PCA:** the first 5 components keep **95%** of the variance (the first one alone keeps 48%).
3. **KMeans:** an elbow plot plus silhouette plots for k = 2 to 9 pointed to **k = 3**.
4. **Labelled the clusters** by their averages, and drew them on a world map with Plotly.
5. **Saved the scaler, PCA and model** with pickle, so a new country can be placed into a cluster.

## 📊 The three clusters

| Cluster | Countries | Child mortality (per 1,000) | Income per person | Life expectancy | Children per woman |
|---|---|---|---|---|---|
| 🔴 **Under-developed** | **48** | **91.6** | **$3,938** | **59.6 yrs** | **4.95** |
| 🟡 Developing | 82 | 21.5 | $12,281 | 72.9 yrs | 2.31 |
| 🟢 Developed | 37 | 5.2 | $41,361 | 80.0 yrs | 1.76 |

**Recommendation:** focus the funds on the **48 under-developed countries**, mostly in sub-Saharan Africa (Chad, Niger, Burundi, the Central African Republic and others), plus Afghanistan, Haiti, Yemen and a few more. Child mortality there is **18 times** that of developed countries, and life expectancy is 20 years shorter.

## 🚀 Run it

```bash
pip install pandas numpy matplotlib seaborn plotly scikit-learn yellowbrick
```

Open `Country Data Segmentation Using Socio Economic factors.ipynb`. The data is in the same folder.

See [Disclaimer.md](Disclaimer.md) for data credits.
