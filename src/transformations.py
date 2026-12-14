import pandas as pd


LEAD_TIME_BINS = [-1, 7, 30, 90, 180, 365, float("inf")]
LEAD_TIME_LABELS = [
    "0-7 hari",
    "8-30 hari",
    "31-90 hari",
    "91-180 hari",
    "181-365 hari",
    ">365 hari",
]


def add_lead_time_group(data: pd.DataFrame) -> pd.DataFrame:
    """Create ordered categorical bins for lead_time."""
    df = data.copy()
    df["lead_time_group"] = pd.cut(
        df["lead_time"],
        bins=LEAD_TIME_BINS,
        labels=LEAD_TIME_LABELS,
        ordered=True,
    )
    return df


def cancellation_summary(data: pd.DataFrame, group_cols) -> pd.DataFrame:
    """Compute total reservations, canceled counts, not-canceled counts, and cancellation rate (%)."""
    result = (
        data.groupby(group_cols, dropna=False, observed=False)
        .agg(
            total_reservations=("is_canceled", "size"),
            total_canceled=("is_canceled", "sum"),
        )
        .reset_index()
    )
    result["cancellation_rate"] = (
        result["total_canceled"] / result["total_reservations"] * 100
    )
    result["total_not_canceled"] = (
        result["total_reservations"] - result["total_canceled"]
    )
    return result


def calculate_summary(data: pd.DataFrame) -> dict:
    """Summarize observation count and 'children' distribution metrics for sensitivity analysis."""
    zero_children_count = (data["children"] == 0).sum()
    n = len(data)
    return {
        "Number of Observations": n,
        "Missing Children": int(data["children"].isna().sum()),
        "Mean Children": float(data["children"].mean()),
        "Median Children": float(data["children"].median()),
        "Standard Deviation": float(data["children"].std()),
        "Zero Children (%)": float(zero_children_count / n * 100) if n > 0 else 0.0,
    }