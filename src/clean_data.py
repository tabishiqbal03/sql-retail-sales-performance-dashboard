"""
clean_data.py
-------------
Loads the raw Superstore Sales CSV, cleans and validates the data,
and saves a processed version ready for loading into SQLite.

Run:
    python src/clean_data.py
"""

import os
import re
import sys

import pandas as pd


# ---------------------------------------------------------------
# 1. Project paths
# ---------------------------------------------------------------
BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

RAW_DIR = os.path.join(
    BASE_DIR,
    "data",
    "raw",
)

PROCESSED_DIR = os.path.join(
    BASE_DIR,
    "data",
    "processed",
)

RAW_FILE = os.path.join(
    RAW_DIR,
    "superstore_sales.csv",
)

CLEAN_FILE = os.path.join(
    PROCESSED_DIR,
    "clean_superstore_sales.csv",
)


# ---------------------------------------------------------------
# 2. Expected columns
# ---------------------------------------------------------------
REQUIRED_COLUMNS = {
    "row_id",
    "order_id",
    "order_date",
    "ship_date",
    "ship_mode",
    "customer_id",
    "customer_name",
    "segment",
    "country",
    "city",
    "state",
    "postal_code",
    "region",
    "product_id",
    "category",
    "sub_category",
    "product_name",
    "sales",
    "quantity",
    "discount",
    "profit",
}

TEXT_COLUMNS = [
    "order_id",
    "ship_mode",
    "customer_id",
    "customer_name",
    "segment",
    "country",
    "city",
    "state",
    "region",
    "product_id",
    "category",
    "sub_category",
    "product_name",
]

NUMERIC_COLUMNS = [
    "row_id",
    "sales",
    "quantity",
    "discount",
    "profit",
]


# ---------------------------------------------------------------
# 3. Helper functions
# ---------------------------------------------------------------
def find_raw_file():
    """
    Find superstore_sales.csv.

    If the expected filename is missing, accept a single CSV file
    inside data/raw as a fallback.
    """
    if os.path.exists(RAW_FILE):
        return RAW_FILE

    if os.path.isdir(RAW_DIR):
        csv_files = [
            filename
            for filename in os.listdir(RAW_DIR)
            if filename.lower().endswith(".csv")
        ]

        if len(csv_files) == 1:
            fallback_file = csv_files[0]

            print(
                f"Note: using '{fallback_file}' from data/raw "
                "instead of superstore_sales.csv."
            )

            return os.path.join(
                RAW_DIR,
                fallback_file,
            )

    return None


def to_snake_case(column_name):
    """
    Convert a column name such as 'Order Date' to 'order_date'.
    """
    cleaned_name = column_name.strip()

    cleaned_name = re.sub(
        r"[-/]",
        " ",
        cleaned_name,
    )

    cleaned_name = re.sub(
        r"[^\w\s]",
        "",
        cleaned_name,
    )

    cleaned_name = re.sub(
        r"\s+",
        "_",
        cleaned_name,
    )

    return cleaned_name.lower()


def validate_required_columns(df):
    """
    Confirm that the dataset contains all required fields.
    """
    missing_columns = REQUIRED_COLUMNS.difference(
        df.columns
    )

    if missing_columns:
        raise ValueError(
            "The dataset is missing required columns: "
            f"{sorted(missing_columns)}"
        )


# ---------------------------------------------------------------
# 4. Main cleaning process
# ---------------------------------------------------------------
def main():
    print("Starting data cleaning...")

    raw_path = find_raw_file()

    if raw_path is None:
        print(
            "ERROR: Could not find a CSV file in data/raw."
        )

        print(
            "Place the dataset here:"
        )

        print(
            "  data/raw/superstore_sales.csv"
        )

        sys.exit(1)

    # -----------------------------------------------------------
    # Load raw data
    # -----------------------------------------------------------
    try:
        df = pd.read_csv(
            raw_path,
            encoding="utf-8",
        )

    except UnicodeDecodeError:
        df = pd.read_csv(
            raw_path,
            encoding="latin1",
        )

    print(
        f"Loaded raw file: {raw_path} "
        f"({len(df)} rows, {len(df.columns)} columns)"
    )

    # -----------------------------------------------------------
    # Standardise column names
    # -----------------------------------------------------------
    df.columns = [
        to_snake_case(column)
        for column in df.columns
    ]

    rename_map = {
        "country_region": "country",
        "state_province": "state",
        "subcategory": "sub_category",
    }

    df = df.rename(
        columns=rename_map
    )

    validate_required_columns(df)

    # -----------------------------------------------------------
    # Remove completely empty rows
    # -----------------------------------------------------------
    before_rows = len(df)

    df = df.dropna(
        how="all"
    )

    empty_rows_removed = before_rows - len(df)

    print(
        f"Removed {empty_rows_removed} completely empty rows."
    )

    # -----------------------------------------------------------
    # Parse dates
    # -----------------------------------------------------------
    df["order_date"] = pd.to_datetime(
        df["order_date"],
        errors="coerce",
        dayfirst=False,
    )

    df["ship_date"] = pd.to_datetime(
        df["ship_date"],
        errors="coerce",
        dayfirst=False,
    )

    invalid_order_dates = int(
        df["order_date"].isna().sum()
    )

    invalid_ship_dates = int(
        df["ship_date"].isna().sum()
    )

    df = df.dropna(
        subset=[
            "order_date",
            "ship_date",
        ]
    )

    print(
        f"Removed {invalid_order_dates} rows with invalid order dates."
    )

    print(
        f"Removed {invalid_ship_dates} rows with invalid ship dates."
    )

    # -----------------------------------------------------------
    # Clean text columns
    # -----------------------------------------------------------
    for column in TEXT_COLUMNS:
        df[column] = (
            df[column]
            .astype("string")
            .str.strip()
            .replace("", pd.NA)
            .fillna("Unknown")
        )

    # -----------------------------------------------------------
    # Convert numeric columns
    # -----------------------------------------------------------
    for column in NUMERIC_COLUMNS:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce",
        )

    # -----------------------------------------------------------
    # Remove invalid numeric records
    # -----------------------------------------------------------
    invalid_numeric_mask = (
        df["row_id"].isna()
        | df["sales"].isna()
        | df["quantity"].isna()
        | df["discount"].isna()
        | df["profit"].isna()
        | (df["sales"] < 0)
        | (df["quantity"] <= 0)
        | (df["discount"] < 0)
        | (df["discount"] > 1)
    )

    invalid_numeric_count = int(
        invalid_numeric_mask.sum()
    )

    df = df.loc[
        ~invalid_numeric_mask
    ].copy()

    print(
        f"Removed {invalid_numeric_count} rows with invalid "
        "numeric values."
    )

    # -----------------------------------------------------------
    # Validate shipping dates
    # -----------------------------------------------------------
    invalid_shipping_mask = (
        df["ship_date"] < df["order_date"]
    )

    invalid_shipping_count = int(
        invalid_shipping_mask.sum()
    )

    df = df.loc[
        ~invalid_shipping_mask
    ].copy()

    print(
        f"Removed {invalid_shipping_count} rows where ship date "
        "was earlier than order date."
    )

    # -----------------------------------------------------------
    # Remove duplicate rows
    # -----------------------------------------------------------
    before_rows = len(df)

    df = df.drop_duplicates()

    exact_duplicates_removed = (
        before_rows - len(df)
    )

    print(
        f"Removed {exact_duplicates_removed} exact duplicate rows."
    )

    before_rows = len(df)

    df = df.drop_duplicates(
        subset=["row_id"],
        keep="first",
    )

    duplicate_row_ids_removed = (
        before_rows - len(df)
    )

    print(
        f"Removed {duplicate_row_ids_removed} duplicate row_id records."
    )

    # -----------------------------------------------------------
    # Clean data types and formats
    # -----------------------------------------------------------
    df["row_id"] = (
        df["row_id"]
        .astype(int)
    )

    df["quantity"] = (
        df["quantity"]
        .astype(int)
    )

    df["postal_code"] = (
        df["postal_code"]
        .astype("string")
        .str.strip()
        .str.replace(
            r"\.0$",
            "",
            regex=True,
        )
        .replace("", pd.NA)
        .fillna("Unknown")
    )

    # -----------------------------------------------------------
    # Sort records
    # -----------------------------------------------------------
    df = (
        df
        .sort_values(
            [
                "order_date",
                "order_id",
                "row_id",
            ]
        )
        .reset_index(drop=True)
    )

    # -----------------------------------------------------------
    # Save cleaned output
    # -----------------------------------------------------------
    os.makedirs(
        PROCESSED_DIR,
        exist_ok=True,
    )

    df.to_csv(
        CLEAN_FILE,
        index=False,
    )

    # -----------------------------------------------------------
    # Cleaning summary
    # -----------------------------------------------------------
    print(
        f"Cleaned data saved to: {CLEAN_FILE}"
    )

    print(
        f"Final dataset: {len(df)} rows, "
        f"{len(df.columns)} columns"
    )

    print(
        f"Order date range: "
        f"{df['order_date'].min().date()} to "
        f"{df['order_date'].max().date()}"
    )

    print(
        f"Loss-making rows retained: "
        f"{int((df['profit'] < 0).sum())}"
    )

    print(
        f"Rows with a discount: "
        f"{int((df['discount'] > 0).sum())}"
    )

    print(
        "Data cleaning complete."
    )


if __name__ == "__main__":
    main()