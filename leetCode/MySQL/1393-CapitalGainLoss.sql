-- 1393. Capital Gain/Loss (Medium)
-- https://leetcode.com/problems/capital-gainloss/
-- For each stock, report the total gain or loss over all its buy/sell operations.

# Write your MySQL query statement below
SELECT
    stock_name,
    SUM(CASE WHEN operation = 'Buy' THEN -price ELSE price END) AS capital_gain_loss
FROM Stocks
GROUP BY stock_name;
