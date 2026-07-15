-- =====================================================================
-- 06_customer_analysis.sql
-- Purpose:
-- Identify the top customers by total sales and evaluate their order
-- activity, profitability, purchasing value and regional coverage.
-- Suitable for Power BI customer tables and Excel customer analysis.
-- =====================================================================

WITH customer_summary AS (
    SELECT
        customer_id,
        customer_name,
        segment,

        COUNT(
            DISTINCT region
        ) AS regions_served,

        GROUP_CONCAT(
            DISTINCT region
        ) AS regions,

        COUNT(
            DISTINCT order_id
        ) AS total_orders,

        SUM(
            quantity
        ) AS total_units_purchased,

        ROUND(
            SUM(sales),
            2
        ) AS total_sales,

        ROUND(
            SUM(profit),
            2
        ) AS total_profit,

        ROUND(
            SUM(sales) * 1.0
            / NULLIF(
                COUNT(DISTINCT order_id),
                0
            ),
            2
        ) AS average_order_value,

        ROUND(
            SUM(profit) * 1.0
            / NULLIF(
                SUM(sales),
                0
            ),
            4
        ) AS profit_margin,

        ROUND(
            AVG(discount),
            4
        ) AS average_discount,

        MIN(
            order_date
        ) AS first_order_date,

        MAX(
            order_date
        ) AS most_recent_order_date

    FROM sales_orders

    GROUP BY
        customer_id,
        customer_name,
        segment
)

SELECT
    customer_id,
    customer_name,
    segment,
    regions_served,
    regions,
    total_orders,
    total_units_purchased,
    total_sales,
    total_profit,
    average_order_value,
    profit_margin,
    average_discount,
    first_order_date,
    most_recent_order_date,

    CAST(
        JULIANDAY(most_recent_order_date)
        - JULIANDAY(first_order_date)
        AS INTEGER
    ) AS customer_relationship_days,

    CASE
        WHEN total_sales >= 10000
            THEN 'High value'

        WHEN total_sales >= 5000
            THEN 'Medium value'

        ELSE 'Standard value'
    END AS customer_value_band,

    CASE
        WHEN total_profit < 0
            THEN 'Loss-making customer'

        WHEN profit_margin < 0.05
            THEN 'Low-margin customer'

        ELSE 'Profitable customer'
    END AS management_status

FROM customer_summary

ORDER BY
    total_sales DESC

LIMIT 100;