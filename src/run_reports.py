"""
run_reports.py
--------------
Executes each SQL report against the SQLite database and saves the
results as CSV files in outputs/reports/.

The CSV outputs are designed for use in Excel and Power BI.

Run after build_database.py:
    python src/run_reports.py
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

DATABASE_FILE = os.path.join(
    BASE_DIR,
    "database",
    "management_reporting.db",
)

SQL_DIR = os.path.join(
    BASE_DIR,
    "sql",
)

OUTPUT_DIR = os.path.join(
    BASE_DIR,
    "outputs",
    "reports",
)


# ---------------------------------------------------------------
# 2. Report configuration
# ---------------------------------------------------------------
REPORTS = [
    (
        "01_data_quality_checks.sql",
        "data_quality_checks.csv",
    ),
    (
        "02_kpi_summary.sql",
        "kpi_summary.csv",
    ),
    (
        "03_monthly_sales_trends.sql",
        "monthly_sales_trends.csv",
    ),
    (
        "04_region_performance.sql",
        "region_performance.csv",
    ),
    (
        "05_category_performance.sql",
        "category_performance.csv",
    ),
    (
        "06_customer_analysis.sql",
        "customer_analysis.csv",
    ),
    (
        "07_shipping_performance.sql",
        "shipping_performance.csv",
    ),
    (
        "08_discount_profitability.sql",
        "discount_profitability.csv",
    ),
]


def read_sql_file(
    sql_path: str,
) -> str:
    """
    Read and validate a SQL report file.
    """
    if not os.path.exists(sql_path):
        raise FileNotFoundError(
            f"SQL file not found: {sql_path}"
        )

    with open(
        sql_path,
        "r",
        encoding="utf-8",
    ) as sql_file:
        query = sql_file.read().strip()

    if not query:
        raise ValueError(
            f"SQL file is empty: {sql_path}"
        )

    return query


def main() -> None:
    print("Starting report generation...")

    if not os.path.exists(DATABASE_FILE):
        print(
            f"ERROR: Could not find {DATABASE_FILE}"
        )

        print(
            "Please run 'python src/build_database.py' first."
        )

        sys.exit(1)

    if not os.path.isdir(SQL_DIR):
        print(
            f"ERROR: Could not find SQL folder: {SQL_DIR}"
        )

        sys.exit(1)

    os.makedirs(
        OUTPUT_DIR,
        exist_ok=True,
    )

    success_count = 0
    fail_count = 0

    with sqlite3.connect(
        DATABASE_FILE
    ) as connection:
        for sql_filename, csv_filename in REPORTS:
            sql_path = os.path.join(
                SQL_DIR,
                sql_filename,
            )

            csv_path = os.path.join(
                OUTPUT_DIR,
                csv_filename,
            )

            try:
                query = read_sql_file(
                    sql_path
                )

                report_df = pd.read_sql_query(
                    query,
                    connection,
                )

                report_df.to_csv(
                    csv_path,
                    index=False,
                    encoding="utf-8-sig",
                )

                print(
                    f"[SUCCESS] {sql_filename} "
                    f"-> outputs/reports/{csv_filename} "
                    f"({len(report_df)} rows, "
                    f"{len(report_df.columns)} columns)"
                )

                success_count += 1

            except (
                FileNotFoundError,
                ValueError,
                sqlite3.Error,
                pd.errors.DatabaseError,
            ) as error:
                print(
                    f"[FAILED] {sql_filename} "
                    f"-> {error}"
                )

                fail_count += 1

            except Exception as error:
                print(
                    f"[FAILED] {sql_filename} "
                    f"-> Unexpected error: {error}"
                )

                fail_count += 1

    print(
        "-" * 60
    )

    print(
        f"Report generation complete: "
        f"{success_count} succeeded, "
        f"{fail_count} failed."
    )

    print(
        f"CSV files are saved in: {OUTPUT_DIR}"
    )

    if fail_count > 0:
        sys.exit(1)


if __name__ == "__main__":
    main()