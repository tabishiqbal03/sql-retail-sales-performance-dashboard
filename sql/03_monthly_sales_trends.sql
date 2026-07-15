-- =====================================================================
-- 03_monthly_sales_trends.sql
-- Purpose:
-- Produce monthly sales, profit, order-volume and year-on-year trends.
-- Suitable for Excel pivot charts and Power BI line charts.
-- =====================================================================

WITH monthly_summary AS (
    SELECT
        order_year,
        order_month,
        order_month_name,
        order_year_month,

        COUNT(
            DISTINCT order_id
        ) AS total_orders,

        SUM(
            quantity
        ) AS total_units_sold,

        ROUND(
            SUM(sales),
            2
        ) AS total_sales,

        ROUND(
            SUM(profit),
            2
        ) AS total_profit,

        ROUND(
            SUM(profit) * 1.0
            / NULLIF(
                SUM(sales),
                0
            ),
            4
        ) AS profit_margin

    FROM sales_orders

    GROUP BY
        order_year,
        order_month,
        order_month_name,
        order_year_month
)

SELECT
    current_month.order_year,
    current_month.order_month,
    current_month.order_month_name,
    current_month.order_year_month,
    current_month.total_orders,
    current_month.total_units_sold,
    current_month.total_sales,
    current_month.total_profit,
    current_month.profit_margin,

    prior_year.total_sales
        AS sales_same_month_prior_year,

    ROUND(
        (
            current_month.total_sales
            - prior_year.total_sales
        ) * 1.0
        / NULLIF(
            prior_year.total_sales,
            0
        ),
        4
    ) AS year_on_year_sales_change

FROM monthly_summary AS current_month

LEFT JOIN monthly_summary AS prior_year
    ON current_month.order_month = prior_year.order_month
    AND current_month.order_year = prior_year.order_year + 1

ORDER BY
    current_month.order_year,
    current_month.order_month;