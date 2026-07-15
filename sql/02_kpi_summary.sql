-- =====================================================================
-- 02_kpi_summary.sql
-- Purpose:
-- Produce headline management-information KPIs in a single row.
-- Suitable for Excel or Power BI KPI cards.
-- =====================================================================

SELECT
    ROUND(
        SUM(sales),
        2
    ) AS total_sales,

    ROUND(
        SUM(profit),
        2
    ) AS total_profit,

    SUM(quantity) AS total_units_sold,

    COUNT(
        DISTINCT order_id
    ) AS total_orders,

    COUNT(
        DISTINCT customer_id
    ) AS total_customers,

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
    ) AS overall_profit_margin,

    ROUND(
        AVG(discount),
        4
    ) AS average_discount,

    ROUND(
        AVG(shipping_days),
        1
    ) AS average_shipping_days,

    SUM(
        CASE
            WHEN profit < 0 THEN 1
            ELSE 0
        END
    ) AS loss_making_line_items

FROM sales_orders;