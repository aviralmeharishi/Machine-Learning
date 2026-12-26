<div align="center">

# 🤖 Machine Learning Projects

### 16 end-to-end projects: classification, regression and clustering — with honest held-out scores

![Projects](https://img.shields.io/badge/Projects-16-2ea043)
![Kaggle](https://img.shields.io/badge/Kaggle_Playground-8-20BEFF?logo=kaggle&logoColor=white)
![Rows](https://img.shields.io/badge/Kaggle_Train_Rows-5.2M%2B-blue)
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white)
![XGBoost](https://img.shields.io/badge/XGBoost-006400)
![LightGBM](https://img.shields.io/badge/LightGBM-9ACD32)
![CatBoost](https://img.shields.io/badge/CatBoost-FFCC00)

</div>

---

## 📊 Portfolio at a glance

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/portfolio_overview_dark.png"><img src="assets/portfolio_overview.png" width="95%" alt="16 projects by task type and source mix"></picture></p>

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dataset_scale_dark.png"><img src="assets/dataset_scale.png" width="95%" alt="Scale of the 8 Kaggle Playground datasets (~5.2M training rows total)"></picture></p>

---

## 🎯 How to read this repo

Every supervised project reports its score on data the model **never saw during training**. Where a result is too good to be true, weak, or caveated, the README says so plainly:

| | |
|---|---|
| 📉 **Overfitting caught** | [Hotel Cancellation](Hotel%20Cancellation): the heavily tuned XGBoost scored **0.95** in CV but dropped to **0.67** on future bookings |
| 🚨 **Leakage explained** | [Obesity Risk](Obesity%20and%20Life%20Style%20Prediction): ~100% accuracy came from height/weight inputs and 71% duplicate rows. Fixed in [BodyScope](https://github.com/aviralmeharishi/bodyscope-your_ai_health_companion) |
| 🔇 **No signal, said plainly** | [Backpack Price](Backpack%20Price%20Prediction) and [Insurance Premium](Insurance%20Premium%20Prediction): best models barely beat predicting the average |
| ⚖️ **Imbalance trap flagged** | [Credit Card Fraud](Credit%20Card%20Fraud%20detection): only **1.67%** fraud — predicting all "legit" gives 98.3% accuracy, so **ROC-AUC** is used instead |
| 📐 **Effect size over p-values** | [Airline Satisfaction](Airline%20Shipment%20satisfaction): at ~700k rows every feature has p ≪ 0.05, so **Cramér's V** separates real drivers from noise |
| 🧪 **Optimistic CV noted** | [Loan Payback](Loan%20Payback%20Prediction): early stopping ran on each validation fold, so the notebook explicitly notes slight optimism |

---

## 🧭 Classification (8)

<table>
<tr>
<td width="33%" valign="top">
<a href="Airline%20Shipment%20satisfaction"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/gallery/airline_dark.png"><img src="assets/gallery/airline.png" alt="Airline Passenger Satisfaction"></picture></a>

**✈️ [Airline Satisfaction](Airline%20Shipment%20satisfaction)**<br>
<sub>Kaggle S6E10, 700k flights. CatBoost reaches <b>ROC-AUC 0.9581</b> (F1 0.93). Online boarding is the top driver (Cramér's V 0.65).</sub>

</td>
<td width="33%" valign="top">
<a href="Loan%20Payback%20Prediction"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/gallery/loan_payback_dark.png"><img src="assets/gallery/loan_payback.png" alt="Loan Payback Prediction"></picture></a>

**💳 [Loan Payback](Loan%20Payback%20Prediction)**<br>
<sub>Kaggle S5E11, 594k loans. 18-model race → 5-fold tuned blend (LGBM + XGB + CatBoost) hits <b>OOF ROC-AUC 0.9233</b>.</sub>

</td>
<td width="33%" valign="top">
<a href="Hotel%20Cancellation"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/gallery/hotel_dark.png"><img src="assets/gallery/hotel.png" alt="Hotel Cancellations"></picture></a>

**🏨 [Hotel Cancellations](Hotel%20Cancellation)**<br>
<sub>Trained on 18 months of bookings and tested on the next 3. <b>F1 0.76</b>; tuned XGBoost fell from 0.95 CV to 0.67 on future bookings.</sub>

</td>
</tr>
<tr>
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
<td width="33%" valign="top">
<a href="Depression%20Prediction"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/gallery/depression_dark.png"><img src="assets/gallery/depression.png" alt="Depression Prediction"></picture></a>

**🧠 [Depression Prediction](Depression%20Prediction)**<br>
<sub>A survey of 2,556 people. AdaBoost reaches <b>κ 0.95</b>, with a clear note that it is not a diagnostic tool.</sub>

</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="Obesity%20and%20Life%20Style%20Prediction"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/gallery/obesity_dark.png"><img src="assets/gallery/obesity.png" alt="Obesity Risk (SQL + ML)"></picture></a>

**🍔 [Obesity Risk (SQL + ML)](Obesity%20and%20Life%20Style%20Prediction)**<br>
<sub>SQL cleaning plus EDA. The ~100% accuracy is <b>leakage</b> (height/weight inputs, 71% duplicates), explained here and fixed in BodyScope.</sub>

</td>
<td width="33%" valign="top">
<a href="Credit%20Card%20Fraud%20detection"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/gallery/fraud_dark.png"><img src="assets/gallery/fraud.png" alt="Credit Card Fraud Detection"></picture></a>

**🚨 [Credit Card Fraud](Credit%20Card%20Fraud%20detection)**<br>
<sub>Kaggle S6, ~700k txns (1.67% fraud). Feature-engineered shallow HistGB with 5-fold CV. <i>Notebook saved without outputs.</i></sub>

</td>
<td width="33%"></td>
</tr>
</table>

## 📈 Regression (6)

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
<sub>Kaggle S5E5, 750k rows. CatBoost <b>RMSLE 0.061</b>, about 9× better than linear models.</sub>

</td>
<td width="33%" valign="top">
<a href="Podcast%20Listening%20Time%20Prediction"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/gallery/podcast_dark.png"><img src="assets/gallery/podcast.png" alt="Podcast Listening Time"></picture></a>

**🎙️ [Podcast Listening Time](Podcast%20Listening%20Time%20Prediction)**<br>
<sub>Kaggle S5E4, 750k episodes. Tuned XGBoost is off by <b>12.7 minutes</b> on an average listen of 45 minutes.</sub>

</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="Sticker%20Sales%20Forecasting"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/gallery/sticker_dark.png"><img src="assets/gallery/sticker.png" alt="Sticker Sales Forecasting"></picture></a>

**🏷️ [Sticker Sales Forecasting](Sticker%20Sales%20Forecasting)**<br>
<sub>Kaggle S5E1, 230k daily sales rows. A Poisson-loss tree did best (<b>MAPE 0.33</b>), with notes on what to fix next.</sub>

</td>
<td width="33%" valign="top">
<a href="Backpack%20Price%20Prediction"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/gallery/backpack_dark.png"><img src="assets/gallery/backpack.png" alt="Backpack Price"></picture></a>

**🎒 [Backpack Price](Backpack%20Price%20Prediction)**<br>
<sub>Kaggle S5E2, 300k rows. Best RMSE ($39.01) <b>equals the price spread</b>: the features hold almost no signal, stated plainly.</sub>

</td>
<td width="33%" valign="top">
<a href="Insurance%20Premium%20Prediction"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/gallery/insurance_dark.png"><img src="assets/gallery/insurance.png" alt="Insurance Premium"></picture></a>

**🛡️ [Insurance Premium](Insurance%20Premium%20Prediction)**<br>
<sub>Kaggle S4E12, 1.2M rows. LightGBM explains just <b>5%</b> of the variance — an honest result on noisy synthetic data.</sub>

</td>
</tr>
</table>

## 🧩 Clustering (2)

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

## 🔬 Visual highlights

Two charts straight from the project notebooks that capture what this repo cares about most — **measuring effect size** when data is huge, and **calling out flat performance** when features lack signal:

<table>
<tr>
<td width="50%" align="center">
<b>Effect size on 700k flights (Cramér's V)</b><br>
<a href="Airline%20Shipment%20satisfaction"><img src="Airline%20Shipment%20satisfaction/images/cramers_v.png" width="100%" alt="Cramer's V feature strength on Airline Satisfaction"></a>
<sub><i>Online boarding (0.65) and Class (0.56) dominate; Gender (0.01) is negligible even though p ≪ 0.05.</i></sub>
</td>
<td width="50%" align="center">
<b>No-signal benchmark (Backpack Price RMSE)</b><br>
<a href="Backpack%20Price%20Prediction"><img src="Backpack%20Price%20Prediction/images/model_comparison_rmse.png" width="100%" alt="Model comparison RMSE on Backpack Price"></a>
<sub><i>Nearly every tuned model converges at ~39.01 — the target's own spread.</i></sub>
</td>
</tr>
</table>

---

## 📋 All 16 projects summary

| # | Project | Task | Dataset / Scale | Best Model | Key Held-Out Score |
|---:|---|---|---:|---|---|
| 1 | [Airline Satisfaction](Airline%20Shipment%20satisfaction) | Classification | Kaggle S6E10 (700k) | CatBoost | **ROC-AUC 0.9581** · F1 0.925 |
| 2 | [Loan Payback](Loan%20Payback%20Prediction) | Classification | Kaggle S5E11 (594k) | LGBM + XGB + CB blend | **OOF ROC-AUC 0.9233** |
| 3 | [Credit Card Fraud](Credit%20Card%20Fraud%20detection) | Classification | Kaggle S6 (~700k, 1.67% fraud) | Shallow HistGB (depth 2) | *Notebook saved w/o outputs* |
| 4 | [Hotel Cancellations](Hotel%20Cancellation) | Classification | Future bookings (3,583 test) | Soft Voting / XGBoost | **F1 0.76** (overfit caught: 0.67) |
| 5 | [Personal Loan](Loan%20Case%20Study) | Classification | Thera Bank (5,000) | CatBoost | **F1 0.93** (9.6% positive rate) |
| 6 | [Placement](Placement) | Classification | Campus data | Tuned Naive Bayes | **Recall 0.80** |
| 7 | [Depression](Depression%20Prediction) | Classification | Survey (2,556) | AdaBoost | **κ 0.95** *(not diagnostic)* |
| 8 | [Obesity Risk](Obesity%20and%20Life%20Style%20Prediction) | Classification | Lifestyle (SQL + ML) | — | *~100% leakage explained* |
| 9 | [Concrete Strength](Concrete%20Strength%20Prediction) | Regression | Mix composition | XGBoost | **R² 0.94** (~4 MPa error) |
| 10 | [Calorie Expenditure](Calories%20Expenditure%20Prediction) | Regression | Kaggle S5E5 (750k) | CatBoost | **RMSLE 0.061** |
| 11 | [Podcast Listening Time](Podcast%20Listening%20Time%20Prediction) | Regression | Kaggle S5E4 (750k) | Tuned XGBoost | **RMSE 12.7 min** |
| 12 | [Sticker Sales](Sticker%20Sales%20Forecasting) | Regression | Kaggle S5E1 (230k) | Poisson-loss tree | **MAPE 0.33** |
| 13 | [Backpack Price](Backpack%20Price%20Prediction) | Regression | Kaggle S5E2 (300k) | Shallow XGBoost | **RMSE $39.01** *(weak signal)* |
| 14 | [Insurance Premium](Insurance%20Premium%20Prediction) | Regression | Kaggle S4E12 (1.2M) | LightGBM | **R² ≈ 0.05** *(noisy synthetic)* |
| 15 | [Country Segmentation](Country%20Segmentation%20%28Unsupervised%20Learning%29) | Clustering | 167 countries | PCA + KMeans | **48 under-developed** identified |
| 16 | [Mall Customers](Mall%20Customer%20Segmentation%20%28Unsupervised%20Learning%29) | Clustering | Customer spend | KMeans vs Hierarchical | **4 segments** (589 targetable) |

---

## 🧰 Toolkit

| Stage | What I use |
|---|---|
| Cleaning | pandas, SQL (MySQL), IQR capping, KNN / mode / median / bucketed imputation |
| Features | ratio features, date parts, Yeo-Johnson, VIF checks, PCA, risk-flag aggregates |
| Models | linear models, Naive Bayes, KNN, trees, random forest, AdaBoost, HistGB, gradient boosting, XGBoost, LightGBM, CatBoost, voting and blending |
| Validation & Tuning | Stratified K-Fold CV, time-based holdouts, GridSearchCV, RandomizedSearchCV |
| Clustering | KMeans, agglomerative clustering, elbow and silhouette plots, cophenetic correlation |
| Explaining & Stats | feature importance, SHAP, chi-square, Cramér's V, Kruskal-Wallis, ANOVA |

## 🚀 Run any project

```bash
git clone https://github.com/aviralmeharishi/Machine-Learning.git
cd Machine-Learning
pip install -r requirements.txt
```

Each folder's README lists what that project needs. The Kaggle projects note which files to download from the competition page.

---

<div align="center">

Made by <a href="https://github.com/aviralmeharishi">Aviral Meharishi</a> · More: <a href="https://github.com/aviralmeharishi/Data-Explorations">EDA projects</a> · <a href="https://github.com/aviralmeharishi/sql">SQL case studies</a> · <a href="https://github.com/aviralmeharishi/Sentiment-Analysis">Union Budget NLP</a>

</div>
