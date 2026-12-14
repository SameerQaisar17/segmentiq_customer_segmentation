import pandas as pd

FEATURE_COLUMNS = [
    "Age",
    "AnnualIncome",
    "SpendingScore",
    "PurchaseFrequency",
    "AverageOrderValue"
]


def load_and_clean_data():

    df = pd.read_csv("data/customers.csv")

    required_columns = [
        "CustomerID",
        "Gender"
    ] + FEATURE_COLUMNS

    missing_columns = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing columns: {missing_columns}"
        )

    df = df.drop_duplicates(
        subset=["CustomerID"]
    )

    for column in FEATURE_COLUMNS:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

        df[column] = df[column].fillna(
            df[column].median()
        )

    df["Gender"] = (
        df["Gender"]
        .fillna("Unknown")
        .astype(str)
    )

    df = df.dropna(
        subset=["CustomerID"]
    )

    df = df.reset_index(drop=True)

    return df


def get_model_features(df):

    return df[FEATURE_COLUMNS].copy()