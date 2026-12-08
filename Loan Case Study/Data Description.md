# Data Description: Thera Bank Personal Loan

`Data.xlsx` has **5,000 rows** and **14 columns** in one sheet (`Sheet1`). There are no missing values and no duplicate rows.

| Column | Type | Values / range | Meaning |
|---|---|---|---|
| ID | integer | 1 to 5000 | Running customer number. |
| Age | integer | 23 to 67 | Customer age in years (23 to 67). |
| Experience | integer | -3 to 43 | Years of professional experience. 52 rows hold a negative value (as low as -3), which is not possible. |
| Income | integer | 8 to 224 | Annual income, in thousands of dollars. |
| ZIP Code | integer | 9307 to 96651 | Home ZIP code (467 distinct values). Stored as a number, so a leading zero would be lost. |
| Family | integer | 1, 2, 3, 4 | Family size (1 to 4). |
| CCAvg | decimal | 0 to 10 | Average monthly credit card spending, in thousands of dollars. |
| Education | integer | 1, 2, 3 | Education level: 1 = undergraduate, 2 = graduate, 3 = advanced or professional. |
| Mortgage | integer | 0 to 635 | Value of the house mortgage, in thousands of dollars. 0 means no mortgage. |
| Personal Loan | integer | 0, 1 | Target. Whether the customer accepted the personal loan in the last campaign (1 = yes, 0 = no). 9.6% said yes. |
| Securities Account | integer | 0, 1 | Whether the customer has a securities account with the bank (1 = yes, 0 = no). |
| CD Account | integer | 0, 1 | Whether the customer has a certificate of deposit account with the bank (1 = yes, 0 = no). |
| Online | integer | 0, 1 | Whether the customer uses internet banking (1 = yes, 0 = no). |
| CreditCard | integer | 0, 1 | Whether the customer uses a credit card issued by this bank (1 = yes, 0 = no). |

## Things to know before using it

- `Experience` has 52 negative values (minimum -3). They are data-entry errors. Decide whether to take the absolute value or treat them as missing, and say which in the notebook.
- `ZIP Code` is a label, not a quantity. Do not feed it to a model as a plain number. One ZIP code has only four digits (9307), so check it before grouping by region.
- The target is imbalanced (about 1 in 10 customers took the loan), so accuracy alone looks good even for a model that never predicts a loan. Look at precision, recall and F1 too.
- `ID` carries no information about the customer and should be dropped before modelling.
