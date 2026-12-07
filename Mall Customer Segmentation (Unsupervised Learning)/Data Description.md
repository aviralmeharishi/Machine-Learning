# Data Description: Mall Customers

The file has **2,141 rows** and **5 columns**. There are no missing values. Exact duplicate rows: 0.

| Column | Type | Non-null | Values / range | Meaning |
|---|---|---|---|---|
| CustomerID | integer | 2,141 | 1 to 2141 | Running customer number. |
| Gender | text | 2,141 | Female, LGBTQAB+, Male | Customer gender label as given in the file. |
| Age | integer | 2,141 | 18 to 86 | Customer age in years. |
| Annual Income (k$) | integer | 2,141 | 5 to 137 | Annual income in thousands of dollars. |
| Spending Score (1-100) | integer | 2,141 | 1 to 100 | Score from 1 to 100 assigned by the mall based on spending behaviour. |

## Things to know before using it

- This copy has 2,141 customers. The widely shared version of this dataset has 200, so this file is a larger variant. Compare numbers with that version carefully.
- `Gender` has three labels here (Male, Female and LGBTQAB+), not two. Check how each is counted before encoding or grouping.
- There is no target column. Clustering uses the numeric columns, usually `Annual Income (k$)` and `Spending Score (1-100)`, so scale them first.
