-- =====================================================================
-- 08_discount_profitability.sql
-- Purpose:
-- Analyse how discount levels affect sales, profit and margin.
-- Suitable for Power BI bar charts, scatter charts and Excel summaries.
-- =====================================================================

WITH discount_summary AS (
    SELECT
        CASE
            WHEN discount = 0
                THEN '0% (No Discount)'

            WHEN discount > 0
              AND discount <= 0.10
                THEN '1-10%'

            WHEN discount > 0.10
              AND discount <= 0.20
                THEN '11-20%'

            WHEN discount > 0.20
              AND discount <= 0.30
                THEN '21-30%'

            WHEN discount > 0.30
              AND discount <= 0.50
                THEN '31-50%'

            ELSE '50%+'
        END AS discount_band,

        CASE
            WHEN discount = 0 THEN 1
            WHEN discount <= 0.10 THEN 2
            WHEN discount <= 0.20 THEN 3
            WHEN discount <= 0.30 THEN 4
            WHEN discount <= 0.50 THEN 5
            ELSE 6
        END AS discount_band_order,

        COUNT(*) AS total_line_items,

        COUNT(
            DISTINCT order_id
        ) AS total_orders,

        SUM(
            quantity
        ) AS total_units_sold,

        ROUND(
            AVG(discount),
            4
        ) AS average_discount,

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
            SUM(
                CASE
                    WHEN profit < 0 THEN 1
                    ELSE 0
                END
            ) * 1.0
            / NULLIF(
                COUNT(*),
                0
            ),
            4
        ) AS loss_making_line_rate

    FROM sales_orders

    GROUP BY
        discount_band,
        discount_band_order
)

SELECT
    discount_band,
    discount_band_order,
    total_line_items,
    total_orders,
    total_units_sold,
    average_discount,
    total_sales,
    total_profit,
    profit_margin,
    loss_making_line_rate,

    CASE
        WHEN total_profit < 0
            THEN 'Loss-making discount band'

        WHEN profit_margin < 0.05
            THEN 'Low margin'

        WHEN loss_making_line_rate >= 0.50
            THEN 'High loss exposure'

        ELSE 'Profitable'
    END AS management_status

FROM discount_summary

ORDER BY
    discount_band_order;