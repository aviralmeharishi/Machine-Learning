"""
Mere_functions_final.py

A collection of helper functions for data loading, data splitting,
statistical relevance testing and classification model validation.
"""

import pickle

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    cohen_kappa_score, confusion_matrix, classification_report,
    roc_auc_score, roc_curve,
)
from sklearn.preprocessing import label_binarize

from scipy.stats import (
    shapiro, levene, f_oneway, kruskal,
    pearsonr, spearmanr, chi2_contingency, fisher_exact,
)


# ---------------------------------------------------------------------------
# Basic data helpers
# ---------------------------------------------------------------------------

def read_data(path):
    """
    Read a CSV file and return it as a DataFrame.

    Parameters:
    - path : str - Location of the CSV file.

    Returns:
    - pd.DataFrame
    """
    try:
        return pd.read_csv(path)
    except FileNotFoundError:
        print(f"The file could not be found at: {path}")
        raise
    except Exception as e:
        print(f"An unexpected error occurred while reading the file: {e}")
        raise


def x_y_split(data: pd.DataFrame, target_variable: str):
    """
    Split a dataset into features (X) and target (y).

    Parameters:
    - data            : pd.DataFrame - The input dataset.
    - target_variable : str          - Name of the target column.

    Returns:
    - x : pd.DataFrame - All columns except the target.
    - y : pd.Series    - The target column.
    """
    x = data.drop(columns=[target_variable])
    y = data[target_variable]
    return x, y


def train_test(data: pd.DataFrame, target_variable: str, test_size=0.2, rs=42, stratify=False):
    """
    Split a dataset into training and testing sets.

    Parameters:
    - data            : pd.DataFrame - The input dataset.
    - target_variable : str          - Name of the target column.
    - test_size       : float        - Share of data used for testing (default 0.2).
    - rs              : int          - Random seed for repeatable results.
    - stratify        : bool         - If True, the class ratio is kept the same
                                       in both sets (useful for classification).

    Returns:
    - x_train, x_test, y_train, y_test
    """
    x, y = x_y_split(data, target_variable)
    return train_test_split(
        x, y,
        test_size=test_size,
        shuffle=True,
        random_state=rs,
        stratify=y if stratify else None,
    )


def save(data: pd.DataFrame, path) -> None:
    """Save a DataFrame as a CSV file, without the index column."""
    data.to_csv(path, index=False)
    print("The file has been saved successfully.")


def obj_to_pickle(obj, path) -> None:
    """
    Save any Python object (for example a model or a scaler) to a pickle file.

    Parameters:
    - obj  : The object to be saved.
    - path : str - Location of the pickle file.
    """
    with open(path, "wb") as file:
        pickle.dump(obj, file)


def rowcols(data):
    """Print the number of rows and columns in a DataFrame."""
    print(f"Number of rows in this data: {data.shape[0]}")
    print(f"Number of columns in this data: {data.shape[1]}")


def minmax(x: pd.Series):
    """
    Print and return the minimum and maximum values of a column.

    Returns:
    - (min_value, max_value)
    """
    min_val = x.min()
    max_val = x.max()
    print(f"Minimum value in this column: {min_val}")
    print(f"Maximum value in this column: {max_val}")
    return min_val, max_val


# ---------------------------------------------------------------------------
# Statistical relevance tests
# ---------------------------------------------------------------------------

def _is_normal(values, alpha=0.05, max_n=5000, seed=42):
    """
    Check whether the values look normally distributed (Shapiro-Wilk test).

    For more than 5000 values, a random sample is used, because the test
    becomes unreliable on very large data.
    """
    values = pd.Series(values).dropna()

    if len(values) < 3 or values.nunique() < 2:
        return False

    if len(values) > max_n:
        values = values.sample(max_n, random_state=seed)

    return shapiro(values)[1] > alpha


def num_num_relevance(df, num_col1, num_col2, alpha=0.05):
    """
    Check the relationship between two numeric columns.

    If both columns are normally distributed, Pearson correlation is used.
    Otherwise, Spearman correlation is used.

    Returns:
    - dict with the method, correlation, p-value and the final decision.
    """
    data = df[[num_col1, num_col2]].dropna()

    # Not enough information to run a reliable test
    if len(data) < 3 or data[num_col1].nunique() < 2 or data[num_col2].nunique() < 2:
        return {
            "col1": num_col1,
            "col2": num_col2,
            "method": "Insufficient data",
            "correlation": None,
            "p_value": None,
            "relevant": False,
            "reason": "Not enough data, or one of the columns is constant",
        }

    x, y = data[num_col1], data[num_col2]

    if _is_normal(x, alpha) and _is_normal(y, alpha):
        corr, p_val = pearsonr(x, y)
        method = "Pearson correlation"
    else:
        corr, p_val = spearmanr(x, y)
        method = "Spearman correlation"

    relevant = bool(p_val < alpha)
    return {
        "col1": num_col1,
        "col2": num_col2,
        "method": method,
        "correlation": corr,
        "p_value": p_val,
        "relevant": relevant,
        "reason": f"{method} (r = {corr:.3f}), {'significant' if relevant else 'not significant'}",
    }


def num_cat_relevance(df, num_col, cat_col, alpha=0.05, min_group_size=3):
    """
    Check the relationship between a numeric column and a categorical column.

    If every group is normally distributed and the variances are equal,
    ANOVA is used. Otherwise, the Kruskal-Wallis test is used.

    Groups smaller than `min_group_size` are left out of the test,
    and their names are returned in the result under "dropped_groups".

    Returns:
    - dict with the method, p-value and the final decision.
    """
    data = df[[num_col, cat_col]].dropna()
    groups = {category: g[num_col] for category, g in data.groupby(cat_col)}

    valid = {k: g for k, g in groups.items() if len(g) >= min_group_size}
    dropped = [k for k in groups if k not in valid]

    if len(valid) < 2:
        return {
            "col1": num_col,
            "col2": cat_col,
            "method": "Insufficient data",
            "p_value": None,
            "relevant": False,
            "dropped_groups": dropped,
            "reason": "There is not enough data in each group for a reliable test",
        }

    valid_groups = list(valid.values())
    all_normal = all(_is_normal(g, alpha) for g in valid_groups)

    if all_normal and levene(*valid_groups)[1] > alpha:
        _, p_val = f_oneway(*valid_groups)
        method = "ANOVA"
    else:
        _, p_val = kruskal(*valid_groups)
        method = "Kruskal-Wallis"

    relevant = bool(p_val < alpha)
    return {
        "col1": num_col,
        "col2": cat_col,
        "method": method,
        "p_value": p_val,
        "relevant": relevant,
        "dropped_groups": dropped,
        "reason": f"{method}, {'significant' if relevant else 'not significant'}",
    }


def cat_cat_relevance(df, col1, col2, alpha=0.05, max_unique_threshold=10):
    """
    Check the association between two categorical columns.

    - The original DataFrame is not changed.
    - Numeric columns with few unique values are treated as categories.
    - Chi-Squared test is used by default.
    - For a 2x2 table with small expected counts, Fisher's exact test is used.
    - Cramer's V is also returned to show how strong the association is.

    Returns:
    - dict with the method, p-value, Cramer's V and the final decision.
    """
    data = df[[col1, col2]].dropna().copy()

    # Treat numeric columns with few unique values as categories
    for col in (col1, col2):
        if pd.api.types.is_numeric_dtype(data[col]) and data[col].nunique() <= max_unique_threshold:
            data[col] = data[col].astype(str)

    contingency = pd.crosstab(data[col1], data[col2])

    # At least two categories are needed in each column
    if contingency.shape[0] < 2 or contingency.shape[1] < 2:
        return {
            "col1": col1,
            "col2": col2,
            "method": "Insufficient categories",
            "p_value": None,
            "cramers_v": None,
            "relevant": False,
            "reason": "There are not enough unique categories to run the test",
        }

    chi2, p_val, _, expected = chi2_contingency(contingency)
    method = "Chi-Squared"
    note = ""

    # The Chi-Squared test is less reliable when expected counts are below 5
    if (expected < 5).any():
        if contingency.shape == (2, 2):
            _, p_val = fisher_exact(contingency)
            method = "Fisher's exact"
        else:
            note = " (warning: some expected counts are below 5, so the result may be unreliable)"

    n = contingency.to_numpy().sum()
    k = min(contingency.shape) - 1
    cramers_v = float(np.sqrt(chi2 / (n * k))) if n > 0 and k > 0 else None

    relevant = bool(p_val < alpha)
    return {
        "col1": col1,
        "col2": col2,
        "method": method,
        "p_value": p_val,
        "cramers_v": cramers_v,
        "relevant": relevant,
        "reason": f"{method}, {'significant' if relevant else 'not significant'}{note}",
    }


# ---------------------------------------------------------------------------
# Classification model validation
# ---------------------------------------------------------------------------

# Global containers that store the saved scores of each model
m, acc, pre, rec, f1, kap = [], [], [], [], [], []
scoreline = pd.DataFrame(columns=[
    "MODEL", "ACCURACY", "PRECISION", "RECALL", "F1 SCORE", "COHEN KAPPA SCORE"
])


def _plot_roc(classes, ytest, soft_pred):
    """Print the ROC-AUC score and plot the ROC curve (binary or multiclass)."""
    plt.figure(figsize=(8, 6))

    if len(classes) == 2:
        roc_auc = roc_auc_score(ytest, soft_pred[:, 1])
        print(f"ROC-AUC Score: {roc_auc:.4f}")
        fpr, tpr, _ = roc_curve(ytest, soft_pred[:, 1], pos_label=classes[1])
        plt.plot(fpr, tpr, label=f"Class {classes[1]} (AUC = {roc_auc:.2f})")
    else:
        roc_auc = roc_auc_score(ytest, soft_pred, multi_class="ovr", average="macro", labels=classes)
        print(f"Macro ROC-AUC Score: {roc_auc:.4f}")
        ytest_bin = label_binarize(ytest, classes=classes)
        for i, c in enumerate(classes):
            fpr, tpr, _ = roc_curve(ytest_bin[:, i], soft_pred[:, i])
            plt.plot(fpr, tpr, label=f"Class {c}")

    plt.plot([0, 1], [0, 1], "k--", label="No Skill")
    plt.xlabel("False Positive Rate")
    plt.ylabel("True Positive Rate")
    plt.title("ROC Curve")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()


def multiclass_model_validation(model, xtrain, ytrain, xtest, ytest, save_scores=None):
    """
    Train a classification model and evaluate it.
    Works for both binary and multiclass problems.

    Parameters:
    - model                    : A scikit-learn style classifier.
    - xtrain, ytrain           : Training features and target.
    - xtest, ytest             : Testing features and target.
    - save_scores              : Controls whether the scores are saved.
        None  -> ask the user through input()
        True  -> save without asking
        False -> do not save

    The saved scores are stored in the global DataFrame `scoreline`.
    """
    global scoreline, m, acc, pre, rec, f1, kap

    print(f"\nTraining: {model.__class__.__name__}")
    model.fit(xtrain, ytrain)

    # Some models cannot give probabilities, so this step is optional
    try:
        soft_pred = model.predict_proba(xtest)
    except AttributeError:
        soft_pred = None
        print("This model does not support probability prediction. ROC-AUC will be skipped.")

    hard_pred = model.predict(xtest)

    print("\nConfusion Matrix:\n", confusion_matrix(ytest, hard_pred))
    print("Cohen Kappa Score:", round(cohen_kappa_score(ytest, hard_pred), 2))
    print("Classification Report:\n", classification_report(ytest, hard_pred))

    if soft_pred is not None:
        try:
            classes = np.unique(ytest)
            if len(classes) < 2:
                print("ROC-AUC cannot be calculated because the test data has only one class.")
            else:
                _plot_roc(classes, ytest, soft_pred)
        except Exception as e:
            print(f"Could not create the ROC-AUC plot: {e}")

    if save_scores is None:
        answer = input("Do you want to save the scores of this model? (y/n): ")
        save_scores = answer.strip().lower() == "y"

    if not save_scores:
        print("The scores were not saved.")
        return

    name = str(model)
    values = (
        accuracy_score(ytest, hard_pred),
        precision_score(ytest, hard_pred, average="macro", zero_division=0),
        recall_score(ytest, hard_pred, average="macro", zero_division=0),
        f1_score(ytest, hard_pred, average="macro", zero_division=0),
        cohen_kappa_score(ytest, hard_pred),
    )

    if name in m:
        # The same model was saved before, so its row is updated instead of repeated
        i = m.index(name)
        acc[i], pre[i], rec[i], f1[i], kap[i] = values
        print("This model was already saved. Its scores have been updated.")
    else:
        m.append(name)
        acc.append(values[0])
        pre.append(values[1])
        rec.append(values[2])
        f1.append(values[3])
        kap.append(values[4])

    scoreline = pd.DataFrame({
        "MODEL": m,
        "ACCURACY": acc,
        "PRECISION": pre,
        "RECALL": rec,
        "F1 SCORE": f1,
        "COHEN KAPPA SCORE": kap,
    })
    print("The scores have been saved to `scoreline`.")
