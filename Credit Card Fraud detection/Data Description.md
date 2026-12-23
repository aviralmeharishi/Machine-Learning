# **Data Description — Fraud Detection (`playground-series-s6e11`)

## 1. Dataset Overview

| File | Rows | Columns | Missing Values | Duplicate Rows | Notes |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `train.csv` | `699,960` | `26` | `0` | `0` | Training records including target `is_fraud` (`~2.0%` positive rate) |
| `test.csv` | `299,984` | `25` | `0` | `0` | Test records with identical feature schema (excluding `is_fraud`) |

---

## 2. Identifier & Target

| Column | Dtype | Unique | Range / Values | Description |
| :--- | :---: | :---: | :--- | :--- |
| `id` | `int64` | `699,960` | `0` – `699,959` (train) | Unique transaction record identifier |
| `is_fraud` | `float64` | `2` | `0.0` (`~98.0%`), `1.0` (`~2.0%`) | Binary fraud target label (present in `train.csv` only) |

---

## 3. Numeric Features (`train.csv`)

| Column | Dtype | Min | Median | Mean | Max | Nulls | Description |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `amount_usd` | `float64` | `1.0` | `27.25` | `79.89` | `6,872.69` | `0` | Transaction amount in USD |
| `hours_since_last_txn` | `float64` | `0.01` | `4.73` | `6.63` | `51.98` | `0` | Hours elapsed since previous transaction |
| `txn_count_last_24h` | `int64` | `0` | `3.0` | `2.98` | `11` | `0` | Number of transactions in the last 24 hours |
| `distance_from_home_km` | `float64` | `0.0` | `10.22` | `13.59` | `57.93` | `0` | Distance from cardholder's home (km) |
| `card_age_months` | `int64` | `25` | `47.0` | `46.86` | `73` | `0` | Age of the payment card in months |
| `customer_age` | `int64` | `18` | `52.0` | `51.43` | `81` | `0` | Age of the customer in years |
| `account_balance_usd` | `float64` | `58.25` | `1,382.74` | `2,065.00` | `99,701.39` | `0` | Customer account balance in USD |
| `cvv_retry_count` | `int64` | `0` | `0.0` | `0.09` | `3` | `0` | Number of failed CVV retry attempts |
| `velocity_score` | `float64` | `0.0` | `18.6` | `18.93` | `72.9` | `0` | Transaction velocity risk score |
| `time_of_day_hour` | `int64` | `0` | `12.0` | `11.76` | `23` | `0` | Hour of day (`0`–`23`) |
| `day_of_week` | `int64` | `0` | `3.0` | `2.98` | `6` | `0` | Day of the week (`0`–`6`) |
| `merchant_risk_score` | `float64` | `0.0` | `34.2` | `35.22` | `100.0` | `0` | Risk score assigned to the merchant (`0`–`100`) |
| `prior_disputes` | `int64` | `0` | `0.0` | `0.15` | `4` | `0` | Count of prior transaction disputes |

---

## 4. Categorical Features (`train.csv`)

| Column | Dtype | Unique | Top Categories & Proportions |
| :--- | :---: | :---: | :--- |
| `merchant_category` | `object` | `12` | `Online Retail` (`22.16%`), `Groceries` (`20.37%`), `Restaurants` (`14.48%`), `Fuel` (`8.55%`), `Electronics` (`6.96%`), `Streaming` (`6.74%`), `Utilities` (`6.00%`), `Healthcare` (`5.13%`), `Travel` (`4.10%`), `Gaming` (`3.40%`), `Gift Cards` (`1.35%`), `Crypto Exchange` (`0.76%`) |
| `card_type` | `object` | `5` | `Visa` (`49.29%`), `Mastercard` (`36.41%`), `Amex` (`6.54%`), `RuPay` (`5.30%`), `Discover` (`2.46%`) |
| `auth_method` | `object` | `5` | `3D Secure` (`30.01%`), `OTP` (`25.03%`), `PIN` (`22.00%`), `Biometric` (`13.38%`), `No Authentication` (`9.58%`) |
| `channel` | `object` | `5` | `Online` (`39.14%`), `POS` (`29.50%`), `Contactless` (`15.09%`), `In-App` (`11.96%`), `ATM` (`4.32%`) |
| `device_type` | `object` | `8` | `Android Phone` (`33.92%`), `iPhone` (`23.53%`), `POS Terminal` (`16.18%`), `Windows PC` (`11.56%`), `Mac` (`4.85%`), `Tablet` (`3.96%`), `Smart Watch` (`3.02%`), `ATM Machine` (`2.98%`) |

---

## 5. Boolean Risk Flags (`train.csv`)

| Column | Dtype | `False` % | `True` % | Description |
| :--- | :---: | :---: | :---: | :--- |
| `is_foreign_transaction` | `bool` | `98.27%` | `1.73%` | Transaction originated outside home country |
| `is_new_merchant` | `bool` | `84.75%` | `15.25%` | First-time transaction with this merchant |
| `used_vpn` | `bool` | `96.62%` | `3.38%` | VPN detected during transaction |
| `ip_country_mismatch` | `bool` | `98.38%` | `1.62%` | IP geolocation differs from card/billing country |
| `billing_shipping_mismatch` | `bool` | `98.71%` | `1.29%` | Billing and shipping addresses do not match |
| `is_ai_generated_scam_attempt` | `bool` | `99.67%` | `0.33%` | Flagged as AI-generated scam attempt |
