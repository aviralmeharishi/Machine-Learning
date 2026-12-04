<div align="center">

# 🤖 Machine Learning Projects

### 13 end-to-end projects: classification, regression and clustering, with honest scores

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white)
![XGBoost](https://img.shields.io/badge/XGBoost-006400)
![LightGBM](https://img.shields.io/badge/LightGBM-9ACD32)
![CatBoost](https://img.shields.io/badge/CatBoost-FFCC00)
![Kaggle](https://img.shields.io/badge/Kaggle-Playground-20BEFF?logo=kaggle&logoColor=white)

</div>

---

## 🎯 How to read this repo

Every supervised project reports its score on data the model **never saw during training**. Where a result is too good to be true, or simply weak, the README says so and explains why:

| | |
|---|---|
| 📉 **Overfitting caught** | [Hotel](Hotel%20Cancellation): the "best" tuned model scored 0.95 in CV but only 0.67 on the future bookings |
| 🚨 **Leakage explained** | [Obesity](Obesity%20and%20Life%20Style%20Prediction): 100% accuracy came from height/weight inputs and duplicate rows. It's fixed in [BodyScope](https://github.com/aviralmeharishi/bodyscope-your_ai_health_companion) |
| 🔇 **No signal, said plainly** | [Backpack](Backpack%20Price%20Prediction) and [Insurance](Insurance%20Premium%20Prediction): the best models barely beat guessing the average |

---

## 🧭 Classification

<table>
<tr>
<td width="33%" valign="top">
<a href="Hotel%20Cancellation"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/gallery/hotel_dark.png"><img src="assets/gallery/hotel.png" alt="Hotel Cancellations"></picture></a>

**🏨 [Hotel Cancellations](Hotel%20Cancellation)**<br>
<sub>Trained on 18 months of bookings and tested on the next 3. <b>F1 0.76</b>, plus a lesson: the heavily tuned model fell from 0.95 in CV to 0.67 on the future bookings.</sub>

</td>
<td width="33%" valign="top">
<a href="Loan%20Case%20Study"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/gallery/loan_dark.png"><img src="assets/gallery/loan.png" alt="Personal Loan Prediction"></picture></a>

**🏦 [Personal Loan Prediction](Loan%20Case%20Study)**<br>
<sub>Only 9.6% of customers say yes. CatBoost reaches <b>F1 0.93</b>, catching 9 in 10 real buyers. Education and income drive the decision.</sub>

</td>
<td width="33%" valign="top">
<a href="Placement"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/gallery/placement_dark.png"><img src="assets/gallery/placement.png" alt="Placement Prediction"></picture></a>

**🎓 [Placement Prediction](Placement)**<br>
<sub>Tuned Naive Bayes matched the boosted trees, with <b>0.80 recall</b>. Placement training lifts the placement rate from 16% to 52%.</sub>

</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="Depression%20Prediction"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/gallery/depression_dark.png"><img src="assets/gallery/depression.png" alt="Depression Prediction"></picture></a>

**🧠 [Depression Prediction](Depression%20Prediction)**<br>
<sub>A survey of 2,556 people. AdaBoost reaches <b>κ 0.95</b>, with a clear note that it is not a diagnostic tool.</sub>

</td>
<td width="33%" valign="top">
<a href="Obesity%20and%20Life%20Style%20Prediction"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/gallery/obesity_dark.png"><img src="assets/gallery/obesity.png" alt="Obesity Risk (SQL + ML)"></picture></a>

**🍔 [Obesity Risk (SQL + ML)](Obesity%20and%20Life%20Style%20Prediction)**<br>
<sub>SQL cleaning plus EDA. The ~100% accuracy is <b>leakage</b> (height and weight inputs, 71% duplicate rows), which is explained here and fixed in BodyScope.</sub>

</td>
<td width="33%"></td>
</tr>
</table>

## 📈 Regression

<table>
<tr>
<td width="33%" valign="top">
<a href="Concrete%20Strength%20Prediction"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/gallery/concrete_dark.png"><img src="assets/gallery/concrete.png" alt="Concrete Strength"></picture></a>

**🏗️ [Concrete Strength](Concrete%20Strength%20Prediction)**<br>
<sub>Built a water-to-cement ratio feature to fix multicollinearity. XGBoost reaches <b>R² 0.94</b>, within about 4 MPa.</sub>

</td>
<td width="33%" valign="top">
<a href="Calories%20Expenditure%20Prediction"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/gallery/calories_dark.png"><img src="assets/gallery/calories.png" alt="Calorie Expenditure"></picture></a>

**🔥 [Calorie Expenditure](Calories%20Expenditure%20Prediction)**<br>
<sub>Kaggle S5E5, 7.5 lakh rows. CatBoost <b>RMSLE 0.061</b>, about 9× better than linear models.</sub>

</td>
<td width="33%" valign="top">
<a href="Podcast%20Listening%20Time%20Prediction"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/gallery/podcast_dark.png"><img src="assets/gallery/podcast.png" alt="Podcast Listening Time"></picture></a>

**🎙️ [Podcast Listening Time](Podcast%20Listening%20Time%20Prediction)**<br>
<sub>Kaggle S5E4. Tuned XGBoost is off by <b>12.7 minutes</b> on an average listen of 45 minutes.</sub>

</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="Sticker%20Sales%20Forecasting"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/gallery/sticker_dark.png"><img src="assets/gallery/sticker.png" alt="Sticker Sales Forecasting"></picture></a>

**🏷️ [Sticker Sales Forecasting](Sticker%20Sales%20Forecasting)**<br>
<sub>Kaggle S5E1, 7 years of daily sales. A Poisson-loss tree did best (<b>MAPE 0.33</b>), with notes on what to fix next.</sub>

</td>
<td width="33%" valign="top">
<a href="Backpack%20Price%20Prediction"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/gallery/backpack_dark.png"><img src="assets/gallery/backpack.png" alt="Backpack Price"></picture></a>

**🎒 [Backpack Price](Backpack%20Price%20Prediction)**<br>
<sub>Kaggle S5E2. The best RMSE ($39.01) <b>equals the price spread</b>: the features hold almost no signal, and the README says so.</sub>

</td>
<td width="33%" valign="top">
<a href="Insurance%20Premium%20Prediction"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/gallery/insurance_dark.png"><img src="assets/gallery/insurance.png" alt="Insurance Premium"></picture></a>

**🛡️ [Insurance Premium](Insurance%20Premium%20Prediction)**<br>
<sub>Kaggle S4E12, 12 lakh rows. LightGBM explains just <b>5%</b> of the variance, an honest result on noisy synthetic data.</sub>

</td>
</tr>
</table>

## 🧩 Clustering

<table>
<tr>
<td width="33%" valign="top">
<a href="Country%20Segmentation%20%28Unsupervised%20Learning%29"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/gallery/country_dark.png"><img src="assets/gallery/country.png" alt="Country Segmentation"></picture></a>

**🌍 [Country Segmentation](Country%20Segmentation%20%28Unsupervised%20Learning%29)**<br>
<sub>PCA + KMeans on 167 countries. <b>48 under-developed countries</b> to focus HELP International's $10M on.</sub>

</td>
<td width="33%" valign="top">
<a href="Mall%20Customer%20Segmentation%20%28Unsupervised%20Learning%29"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/gallery/mall_dark.png"><img src="assets/gallery/mall.png" alt="Mall Customer Segments"></picture></a>

**🛍️ [Mall Customer Segments](Mall%20Customer%20Segmentation%20%28Unsupervised%20Learning%29)**<br>
<sub>KMeans vs hierarchical clustering. <b>4 segments</b>, and 589 high-income, low-spend customers to target.</sub>

</td>
<td width="33%"></td>
</tr>
</table>

---

## 🧰 Toolkit

| Stage | What I use |
|---|---|
| Cleaning | pandas, SQL (MySQL), IQR capping, KNN / mode / median imputation |
| Features | ratio features, date parts, Yeo-Johnson, VIF checks, PCA |
| Models | linear models, Naive Bayes, KNN, trees, random forest, AdaBoost, gradient boosting, XGBoost, LightGBM, CatBoost, voting and stacking |
| Tuning | GridSearchCV, RandomizedSearchCV, K-fold CV |
| Clustering | KMeans, agglomerative clustering, elbow and silhouette plots, cophenetic correlation |
| Explaining | feature importance, SHAP, chi-square and ANOVA tests |

## 🚀 Run any project

```bash
git clone https://github.com/aviralmeharishi/machine-learning.git
cd machine-learning
pip install pandas numpy matplotlib seaborn scipy scikit-learn xgboost lightgbm catboost
```

Each folder's README lists what that project needs. The Kaggle projects say which file to download from the competition page.

---

<div align="center">

Made by <a href="https://github.com/aviralmeharishi">Aviral Meharishi</a> · More: <a href="https://github.com/aviralmeharishi/eda">EDA projects</a> · <a href="https://github.com/aviralmeharishi/sql">SQL case studies</a>

</div>
