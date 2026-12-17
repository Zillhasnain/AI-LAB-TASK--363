from pathlib import Path

import pandas as pd


DATASET_SOURCE = (
    "https://www.kaggle.com/datasets/uciml/"
    "red-wine-quality-cortez-et-al-2009"
)
DATA_FILE = Path(__file__).with_name("winequality-red.csv")
MIRROR_URL = (
    "https://raw.githubusercontent.com/"
    "Udit-Kalra-1117/PCA-Red-Wine-Quality-CSV/main/winequality-red.csv"
)


def load_dataset() -> pd.DataFrame:
    if DATA_FILE.exists():
        source = DATA_FILE
        df = pd.read_csv(source, sep=";", quotechar='"')
    else:
        source = MIRROR_URL
        df = pd.read_csv(source, sep=";", quotechar='"')
    print(f"Dataset source: {DATASET_SOURCE}")
    print(f"Loaded from: {source}")
    return df


def main() -> None:
    df = load_dataset()

    print("\nFirst five rows:")
    print(df.head())

    print("\nLast five rows:")
    print(df.tail())

    print("\nShape (rows, columns):")
    print(df.shape)

    print("\nColumns:")
    print(df.columns.tolist())

    target = "quality"
    candidate_features = [column for column in df.columns if column != target]

    print("\nSelected prediction target:")
    print(target)

    print("\nCandidate input features:")
    print(candidate_features)

    print("\nData checks:")
    print(f"Missing values: {int(df.isna().sum().sum())}")
    print(f"Duplicate rows: {int(df.duplicated().sum())}")

    if df.isna().any().any():
        raise ValueError("The dataset contains missing values.")


if __name__ == "__main__":
    main()
