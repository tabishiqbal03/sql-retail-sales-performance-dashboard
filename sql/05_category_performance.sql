-- =====================================================================
-- 05_category_performance.sql
-- Purpose:
-- Compare sales, profit, units, discounts and margin by category
-- and sub-category.
-- Suitable for Power BI treemaps, ranked bar charts and Excel summaries.
-- =====================================================================

WITH category_summary AS (
    SELECT
        category,
        sub_category,

        COUNT(
            DISTINCT order_id
        ) AS total_orders,

        COUNT(
            DISTINCT product_id
        ) AS distinct_products,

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
        ) AS profit_margin,

        ROUND(
            AVG(discount),
            4
        ) AS average_discount,

        ROUND(
            SUM(sales) * 1.0
            / NULLIF(
                COUNT(DISTINCT order_id),
                0
            ),
            2
        ) AS average_order_value

    FROM sales_orders

    GROUP BY
        category,
        sub_category
)

SELECT
    category,
    sub_category,
    total_orders,
    distinct_products,
    total_units_sold,
    total_sales,
    total_profit,
    profit_margin,
    average_discount,
    average_order_value,

    ROUND(
        total_sales * 1.0
        / NULLIF(
            SUM(total_sales) OVER (),
            0
        ),
        4
    ) AS sales_share,

    CASE
        WHEN total_profit < 0
            THEN 'Loss-making'

        WHEN profit_margin < 0.05
            THEN 'Low margin'

        WHEN average_discount >= 0.30
            THEN 'High discount exposure'

        WHEN profit_margin < 0.10
            THEN 'Moderate margin'

        ELSE 'Healthy'
    END AS management_status

FROM category_summary

ORDER BY
    total_sales DESC;