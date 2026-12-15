-- Sales & Revenue Analyst SQL
-- Load data/sales_data.csv into a table named sales before running.

-- 1. Executive KPIs
SELECT
    COUNT(DISTINCT order_id) AS total_orders,
    SUM(quantity) AS units_sold,
    ROUND(SUM(sales), 2) AS revenue,
    ROUND(SUM(profit), 2) AS profit,
    ROUND(SUM(profit) / NULLIF(SUM(sales), 0), 4) AS profit_margin,
    ROUND(SUM(sales) / COUNT(DISTINCT order_id), 2) AS average_order_value
FROM sales;

-- 2. Monthly revenue and profit trend
SELECT
    strftime('%Y-%m', order_date) AS month,
    ROUND(SUM(sales), 2) AS revenue,
    ROUND(SUM(profit), 2) AS profit,
    ROUND(SUM(profit) / NULLIF(SUM(sales), 0), 4) AS profit_margin
FROM sales
GROUP BY strftime('%Y-%m', order_date)
ORDER BY month;

-- 3. Regional performance
SELECT
    region,
    ROUND(SUM(sales), 2) AS revenue,
    ROUND(SUM(profit), 2) AS profit,
    ROUND(SUM(profit) / NULLIF(SUM(sales), 0), 4) AS profit_margin
FROM sales
GROUP BY region
ORDER BY revenue DESC;

-- 4. Category performance
SELECT
    category,
    ROUND(SUM(sales), 2) AS revenue,
    ROUND(SUM(profit), 2) AS profit,
    ROUND(SUM(profit) / NULLIF(SUM(sales), 0), 4) AS profit_margin
FROM sales
GROUP BY category
ORDER BY revenue DESC;

-- 5. Segment performance
SELECT
    segment,
    COUNT(DISTINCT order_id) AS orders,
    ROUND(SUM(sales), 2) AS revenue,
    ROUND(SUM(profit), 2) AS profit
FROM sales
GROUP BY segment
ORDER BY revenue DESC;

-- 6. Top 10 products
SELECT
    product,
    SUM(quantity) AS units_sold,
    ROUND(SUM(sales), 2) AS revenue,
    ROUND(SUM(profit), 2) AS profit
FROM sales
GROUP BY product
ORDER BY revenue DESC
LIMIT 10;

-- 7. Lowest-margin regions and categories
SELECT
    region,
    category,
    ROUND(SUM(sales), 2) AS revenue,
    ROUND(SUM(profit) / NULLIF(SUM(sales), 0), 4) AS profit_margin
FROM sales
GROUP BY region, category
HAVING SUM(sales) > 0
ORDER BY profit_margin ASC;
