-- =====================================================================
-- 01_data_quality_checks.sql
-- Purpose:
-- Validate the SQLite reporting table before management reports are run.
-- =====================================================================

SELECT
    COUNT(*) AS total_rows,

    SUM(
        CASE
            WHEN order_date IS NULL THEN 1
            ELSE 0
        END
    ) AS missing_order_dates,

    SUM(
        CASE
            WHEN ship_date IS NULL THEN 1
            ELSE 0
        END
    ) AS missing_ship_dates,

    SUM(
        CASE
            WHEN sales IS NULL OR sales < 0 THEN 1
            ELSE 0
        END
    ) AS invalid_sales,

    SUM(
        CASE
            WHEN quantity IS NULL OR quantity <= 0 THEN 1
            ELSE 0
        END
    ) AS invalid_quantity,

    SUM(
        CASE
            WHEN discount IS NULL
              OR discount < 0
              OR discount > 1
            THEN 1
            ELSE 0
        END
    ) AS invalid_discount,

    SUM(
        CASE
            WHEN profit IS NULL THEN 1
            ELSE 0
        END
    ) AS missing_profit,

    SUM(
        CASE
            WHEN ship_date < order_date THEN 1
            ELSE 0
        END
    ) AS invalid_shipping_dates,

    COUNT(DISTINCT order_id) AS unique_orders,

    COUNT(DISTINCT customer_id) AS unique_customers,

    COUNT(DISTINCT row_id) AS unique_row_ids,

    COUNT(*) - COUNT(DISTINCT row_id) AS duplicate_row_ids,

    MIN(order_date) AS earliest_order_date,

    MAX(order_date) AS latest_order_date

FROM sales_orders;