-- =====================================================================
-- 07_shipping_performance.sql
-- Purpose:
-- Compare shipping speed and delivery performance by ship mode and region.
-- Suitable for Power BI bar charts and Excel management summaries.
-- =====================================================================

SELECT
    ship_mode,
    region,

    COUNT(*) AS total_line_items,

    COUNT(
        DISTINCT order_id
    ) AS total_orders,

    ROUND(
        SUM(sales),
        2
    ) AS total_sales,

    ROUND(
        AVG(shipping_days),
        2
    ) AS average_shipping_days,

    MIN(
        shipping_days
    ) AS fastest_shipping_days,

    MAX(
        shipping_days
    ) AS slowest_shipping_days,

    ROUND(
        SUM(
            CASE
                WHEN shipping_days > 5 THEN 1
                ELSE 0
            END
        ) * 1.0
        / NULLIF(
            COUNT(*),
            0
        ),
        4
    ) AS slow_delivery_rate,

    CASE
        WHEN AVG(shipping_days) > 5
            THEN 'Slow - review process'

        WHEN AVG(shipping_days) > 4
            THEN 'Monitor'

        ELSE 'On target'
    END AS management_status

FROM sales_orders

WHERE shipping_days IS NOT NULL

GROUP BY
    ship_mode,
    region

ORDER BY
    average_shipping_days DESC,
    ship_mode,
    region;