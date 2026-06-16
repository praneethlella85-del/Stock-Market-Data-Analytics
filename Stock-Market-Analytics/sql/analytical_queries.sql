-- ==========================================
-- Stock Market Analytics - SQL Queries
-- ==========================================

-- ==================================================
-- Query 1: Daily Price Volatility Analysis
-- Purpose: Calculate daily price volatility percentage swing
-- ==================================================
SELECT 
  ticker,
  trade_date,
  open_price,
  close_price,
  high_price,
  low_price,
  ROUND(((high_price - low_price) / open_price) * 100, 2) AS daily_percentage_swing
FROM 
  `public-data-analytics-498914.stock_data.daily_stock_prices`
WHERE 
  open_price > 0
ORDER BY 
  daily_percentage_swing DESC;


-- ==================================================
-- Query 2: Volatility Analysis (Alternative)
-- Purpose: Analyze volatility patterns
-- ==================================================
SELECT 
  ticker,
  trade_date,
  open_price,
  close_price,
  high_price,
  low_price,
  ROUND(((high_price - low_price) / open_price) * 100, 2) AS daily_percentage_swing
FROM 
  `public-data-analytics-498914.stock_data.daily_stock_prices`
WHERE 
  open_price > 0
ORDER BY 
  daily_percentage_swing DESC;


-- ==================================================
-- Query 3: Top Trading Volume Days
-- Purpose: Identify days with highest trading volume
-- ==================================================
SELECT 
  ticker,
  trade_date,
  volume,
  close_price
FROM 
  `public-data-analytics-498914.stock_data.daily_stock_prices`
ORDER BY 
  volume DESC
LIMIT 10;
