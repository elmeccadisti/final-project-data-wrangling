import pandas as pd


REQUIRED_COLUMNS = [
    "hotel",
    "is_canceled",
    "lead_time",
    "arrival_date_year",
    "arrival_date_month",
    "arrival_date_day_of_month",
    "adults",
    "children",
    "babies",
    "adr",
    "market_segment",
    "deposit_type",
    "reservation_status",
    "reservation_status_date",
]


def add_validation(
    check_id: str,
    check_name: str,
    condition: bool,
    details: str,
    results_list: list | None = None,
) -> dict:
    """Record and print a single validation check result."""
    status = "PASS" if condition else "FAIL"
    record = {
        "ID": check_id,
        "Pemeriksaan": check_name,
        "Status": status,
        "Keterangan": details,
    }
    if results_list is not None:
        results_list.append(record)
    print(f"[{status}] {check_name}: {details}")
    return record


def calculate_quality_metrics(
    data: pd.DataFrame,
    required_columns: list[str] | None = None,
) -> dict:
    """Compute Completeness, Uniqueness, Validity, and Structural Integrity (%)."""
    cols = required_columns or REQUIRED_COLUMNS

    # 1. Completeness
    total_cells = data.size
    completeness = (
        data.notna().sum().sum() / total_cells * 100 if total_cells > 0 else 0.0
    )

    # 2. Uniqueness
    uniqueness = (
        (1 - data.duplicated().sum() / len(data)) * 100 if len(data) > 0 else 0.0
    )

    # 3. Validity
    invalid_count = 0
    checked_count = 0

    if "is_canceled" in data.columns:
        valid_values = data["is_canceled"].dropna()
        invalid_count += (~valid_values.isin([0, 1])).sum()
        checked_count += len(valid_values)

    for col in ["lead_time", "adults", "children", "babies", "adr"]:
        if col in data.columns:
            valid_values = data[col].dropna()
            invalid_count += (valid_values < 0).sum()
            checked_count += len(valid_values)

    validity = (1 - invalid_count / checked_count) * 100 if checked_count > 0 else 0.0

    # 4. Structural Integrity
    available_columns = sum(col in data.columns for col in cols)
    structural_integrity = available_columns / len(cols) * 100 if cols else 0.0

    return {
        "Completeness (%)": float(completeness),
        "Uniqueness (%)": float(uniqueness),
        "Validity (%)": float(validity),
        "Structural Integrity (%)": float(structural_integrity),
    }