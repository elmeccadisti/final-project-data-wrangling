import numpy as np
import pandas as pd


def handle_missing_values(data: pd.DataFrame, method: str = "median") -> pd.DataFrame:
    """Handle missing values in the 'children' column using median imputation or deletion."""
    df = data.copy()

    if method == "median":
        median_value = df["children"].median()
        if pd.isna(median_value):
            raise ValueError("Cannot impute children: no valid values.")
        df["children"] = df["children"].fillna(median_value)
    elif method == "deletion":
        df = df.dropna(subset=["children"])
    else:
        raise ValueError("method must be 'median' or 'deletion'")

    return df


def preprocess_hotel_data(
    h1: pd.DataFrame,
    h2: pd.DataFrame,
    missing_method: str = "median",
) -> pd.DataFrame:
    """
    Reusable preprocessing pipeline for Hotel Booking data.

    Parameters
    ----------
    h1 : pd.DataFrame
        Resort Hotel dataset.
    h2 : pd.DataFrame
        City Hotel dataset.
    missing_method : str, default 'median'
        Strategy for handling missing 'children' values ('median' or 'deletion').

    Returns
    -------
    pd.DataFrame
        Integrated and preprocessed dataset.
    """
    # 1. Integrate both datasets
    data1 = h1.copy().assign(hotel="Resort Hotel")
    data2 = h2.copy().assign(hotel="City Hotel")
    df = pd.concat([data1, data2], ignore_index=True)

    # 2. Identify exact duplicate records (flagged, not dropped)
    df["is_exact_duplicate"] = df.duplicated(keep=False).astype(int)

    # 3. Standardize country values
    df["country"] = df["country"].replace({"CN": "CHN"})

    # 4. Handle invalid ADR values
    df["adr"] = pd.to_numeric(df["adr"], errors="coerce")
    df.loc[df["adr"] < 0, "adr"] = np.nan

    # 5. Convert date column
    df["reservation_status_date"] = pd.to_datetime(
        df["reservation_status_date"], errors="coerce"
    )

    # 6. Ensure children has numeric data type and handle missing values
    df["children"] = pd.to_numeric(df["children"], errors="coerce")
    df = handle_missing_values(df, method=missing_method)

    return df