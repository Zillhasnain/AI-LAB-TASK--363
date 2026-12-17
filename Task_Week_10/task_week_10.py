from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


DATASET_SOURCE = (
    "https://www.kaggle.com/datasets/uciml/"
    "red-wine-quality-cortez-et-al-2009"
)
RAW_FILE = Path(__file__).resolve().parent.parent / "Task_Week_09" / "winequality-red.csv"
OUTPUT_DIR = Path(__file__).resolve().parent
PROCESSED_FILE = OUTPUT_DIR / "winequality-red-processed.csv"
PLOT_FILE = OUTPUT_DIR / "quality_distribution.png"
TARGET = "quality"


def iqr_outlier_counts(df: pd.DataFrame) -> pd.Series:
    numeric = df.select_dtypes(include="number")
    counts = {}
    for column in numeric.columns:
        q1 = numeric[column].quantile(0.25)
        q3 = numeric[column].quantile(0.75)
        iqr = q3 - q1
        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr
        counts[column] = int(((numeric[column] < lower) | (numeric[column] > upper)).sum())
    return pd.Series(counts, name="IQR_outlier_count")


def load_dataset() -> pd.DataFrame:
    if not RAW_FILE.exists():
        raise FileNotFoundError(f"Lab 9 dataset not found: {RAW_FILE}")
    return pd.read_csv(RAW_FILE, sep=";")


def main() -> None:
    df = load_dataset()

    print("Dataset identifier/source:")
    print(DATASET_SOURCE)
    print(f"Raw file: {RAW_FILE}")
    print("Prediction target: quality")

    print("\nShape (rows, columns):")
    print(df.shape)

    print("\nColumns:")
    print(df.columns.tolist())

    print("\nData types:")
    print(df.dtypes)

    print("\nDataFrame info:")
    df.info()

    print("\nDescriptive statistics:")
    print(df.describe().to_string())

    print("\nMissing-value counts:")
    print(df.isna().sum())
    print(f"Total missing values: {int(df.isna().sum().sum())}")

    print("\nDuplicate rows:")
    print(int(df.duplicated().sum()))

    print("\nNumeric/categorical column summary:")
    numeric_columns = df.select_dtypes(include="number").columns.tolist()
    categorical_columns = df.select_dtypes(exclude="number").columns.tolist()
    print(f"Numeric ({len(numeric_columns)}): {numeric_columns}")
    print(f"Categorical ({len(categorical_columns)}): {categorical_columns}")

    print("\nIQR unusual-value counts:")
    print(iqr_outlier_counts(df).to_string())

    print("\nQuality value counts:")
    print(df[TARGET].value_counts().sort_index())

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    df[TARGET].value_counts().sort_index().plot(
        kind="bar", ax=axes[0], color="steelblue", edgecolor="black"
    )
    axes[0].set_title("Red Wine Quality Distribution")
    axes[0].set_xlabel("Quality score")
    axes[0].set_ylabel("Number of wines")

    df["alcohol"].plot(kind="hist", bins=30, ax=axes[1], color="darkorange", edgecolor="black")
    axes[1].set_title("Alcohol Distribution")
    axes[1].set_xlabel("Alcohol (% vol)")
    axes[1].set_ylabel("Frequency")

    fig.tight_layout()
    fig.savefig(PLOT_FILE, dpi=150)
    plt.close(fig)
    print(f"\nSaved plot: {PLOT_FILE}")

    before_rows = len(df)
    cleaned = df.drop_duplicates().copy()
    after_duplicate_rows = len(cleaned)

    # This dataset has no missing values or categorical columns.
    # Numeric target and feature types remain in their existing numeric types.
    cleaned = cleaned.apply(
        lambda column: pd.to_numeric(column, errors="coerce")
        if pd.api.types.is_numeric_dtype(column)
        else column
    )

    features = cleaned.drop(columns=[TARGET])
    target = cleaned[TARGET]

    cleaned.to_csv(PROCESSED_FILE, index=False)

    print("\nPreprocessing summary:")
    print(f"Raw rows: {before_rows}")
    print(f"Exact duplicate rows removed: {before_rows - after_duplicate_rows}")
    print(f"Rows after duplicate removal: {after_duplicate_rows}")
    print("Missing-value strategy: no action; the raw data contains no missing values.")
    print("Data-type strategy: all 12 columns remain numeric; no conversion or encoding was needed.")
    print("Duplicate strategy: exact duplicate rows removed using drop_duplicates().")
    print("Outlier strategy: no outlier rows removed because IQR flags are not proof of error.")
    print(f"Feature matrix shape (before encoding): {features.shape}")
    print(f"Target vector shape: {target.shape}")
    print(f"Saved processed CSV: {PROCESSED_FILE}")

    print("\nEdge-case verification:")
    print(f"Processed duplicate rows: {int(cleaned.duplicated().sum())}")
    print(f"Processed missing values: {int(cleaned.isna().sum().sum())}")
    print(f"Processed columns: {cleaned.columns.tolist()}")
    print(f"Target dtype: {cleaned[TARGET].dtype}")

    if len(cleaned) == before_rows:
        raise AssertionError("Duplicate removal check failed.")
    if cleaned.isna().sum().sum() != 0:
        raise AssertionError("Processed dataset contains missing values.")
    if cleaned.duplicated().sum() != 0:
        raise AssertionError("Processed dataset contains duplicate rows.")
    if TARGET not in cleaned.columns:
        raise AssertionError("Target column is missing.")
    if not all(pd.api.types.is_numeric_dtype(cleaned[column]) for column in cleaned.columns):
        raise AssertionError("A processed column is not numeric.")

    print("All edge-case checks passed.")


if __name__ == "__main__":
    main()
