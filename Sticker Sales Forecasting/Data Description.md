# Data Description: Sticker Sales Forecasting (train.csv)

Source: Kaggle Playground Series, Season 5, Episode 1

The file has **230,130 rows** and **6 columns**. Missing values: `num_sold` (8,871). Exact duplicate rows: 0.

| Column | Type | Non-null | Values / range | Meaning |
|---|---|---|---|---|
| id | integer | 230,130 | 0 to 230129 | Row number. |
| date | text | 230,130 | 2,557 distinct values | Day of the sale, as text in `yyyy-mm-dd` format. Covers 2010-01-01 to 2016-12-31. |
| country | text | 230,130 | Canada, Finland, Italy, Kenya, Norway, Singapore | Country where the sale happened. |
| store | text | 230,130 | Discount Stickers, Premium Sticker Mart, Stickers for Less | Store name. |
| product | text | 230,130 | Holographic Goose, Kaggle, Kaggle Tiers, Kerneler, Kerneler Dark Mode | Sticker product name. |
| num_sold | integer | 221,259 | 5 to 5939 | Number of stickers sold that day. This is the target to forecast. |

## Things to know before using it

- `num_sold` is blank in 8,871 rows. The target cannot be filled blindly. Decide whether to drop, interpolate or model those rows, and say which in the notebook.
- There is one row per day, country, store and product. A single date therefore has many rows, so aggregate before plotting the overall trend.
- `test.csv` has the same columns without `num_sold` and 98,550 rows.
