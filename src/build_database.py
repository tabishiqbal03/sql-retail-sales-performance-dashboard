"""
build_database.py
-----------------
Loads the cleaned Superstore CSV into a local SQLite database and adds
reporting-friendly fields.

This script can be safely re-run. It replaces the sales_orders table
each time so the database matches the latest cleaned CSV.

Run after clean_data.py:
    python src/build_database.py
"""

import os
import sqlite3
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

PROCESSED_DIR = os.path.join(
    BASE_DIR,
    "data",
    "processed",
)

CLEAN_FILE = os.path.join(
    PROCESSED_DIR,
    "clean_superstore_sales.csv",
)

DATABASE_DIR = os.path.join(
    BASE_DIR,
    "database",
)

DATABASE_FILE = os.path.join(
    DATABASE_DIR,
    "management_reporting.db",
)

TABLE_NAME = "sales_orders"


# ---------------------------------------------------------------
# 2. Required columns
# ---------------------------------------------------------------
REQUIRED_COLUMNS = {
    "order_date",
    "ship_date",
    "sales",
    "profit",
    "region",
    "category",
}


def validate_required_columns(
    df: pd.DataFrame,
) -> None:
    """
    Confirm that the cleaned CSV contains the fields required for
    database reporting.
    """
    missing_columns = REQUIRED_COLUMNS.difference(
        df.columns
    )

    if missing_columns:
        raise ValueError(
            "The cleaned dataset is missing required columns: "
            f"{sorted(missing_columns)}"
        )


def main() -> None:
    print("Starting database build...")

    if not os.path.exists(CLEAN_FILE):
        print(
            f"ERROR: Could not find {CLEAN_FILE}"
        )

        print(
            "Please run 'python src/clean_data.py' first."
        )

        sys.exit(1)

    # -----------------------------------------------------------
    # 3. Load cleaned data
    # -----------------------------------------------------------
    try:
        df = pd.read_csv(
            CLEAN_FILE,
            parse_dates=[
                "order_date",
                "ship_date",
            ],
        )

    except (ValueError, OSError, pd.errors.ParserError) as error:
        print(
            "ERROR: The cleaned CSV could not be loaded."
        )

        print(error)
        sys.exit(1)

    print(
        f"Loaded cleaned data: {len(df)} rows, "
        f"{len(df.columns)} columns"
    )

    validate_required_columns(df)

    if df.empty:
        print(
            "ERROR: The cleaned dataset contains no rows."
        )

        sys.exit(1)

    # -----------------------------------------------------------
    # 4. Create reporting-friendly fields
    # -----------------------------------------------------------
    df["order_year"] = (
        df["order_date"].dt.year
    )

    df["order_month"] = (
        df["order_date"].dt.month
    )

    df["order_month_name"] = (
        df["order_date"].dt.month_name()
    )

    df["order_year_month"] = (
        df["order_date"]
        .dt.to_period("M")
        .astype(str)
    )

    df["shipping_days"] = (
        df["ship_date"] - df["order_date"]
    ).dt.days

    df["profit_margin"] = (
        df["profit"]
        .div(
            df["sales"].replace(
                0,
                pd.NA,
            )
        )
        .fillna(0)
        .round(4)
    )

    # -----------------------------------------------------------
    # 5. Convert dates to SQLite-friendly strings
    # -----------------------------------------------------------
    df["order_date"] = (
        df["order_date"]
        .dt.strftime("%Y-%m-%d")
    )

    df["ship_date"] = (
        df["ship_date"]
        .dt.strftime("%Y-%m-%d")
    )

    # -----------------------------------------------------------
    # 6. Create database and replace table
    # -----------------------------------------------------------
    os.makedirs(
        DATABASE_DIR,
        exist_ok=True,
    )

    with sqlite3.connect(
        DATABASE_FILE
    ) as connection:
        df.to_sql(
            TABLE_NAME,
            connection,
            if_exists="replace",
            index=False,
        )

        connection.execute(
            f"""
            CREATE INDEX IF NOT EXISTS idx_order_date
            ON {TABLE_NAME}(order_date);
            """
        )

        connection.execute(
            f"""
            CREATE INDEX IF NOT EXISTS idx_region
            ON {TABLE_NAME}(region);
            """
        )

        connection.execute(
            f"""
            CREATE INDEX IF NOT EXISTS idx_category
            ON {TABLE_NAME}(category);
            """
        )

        connection.execute(
            f"""
            CREATE INDEX IF NOT EXISTS idx_order_year_month
            ON {TABLE_NAME}(order_year_month);
            """
        )

    print(
        f"Database created at: {DATABASE_FILE}"
    )

    print(
        f"Table '{TABLE_NAME}' loaded with "
        f"{len(df)} rows and {len(df.columns)} columns."
    )

    print(
        "Database build complete."
    )


if __name__ == "__main__":
    main()