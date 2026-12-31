# Write your MySQL query statement below
SELECT s.name 
FROM SalesPerson s 
WHERE s.sales_id NOT IN (
    SELECT s.sales_id
    FROM SalesPerson s
    LEFT JOIN Orders o
    ON s.sales_id = o.sales_id
    WHERE o.com_id = (
        SELECT com_id 
        FROM Company 
        WHERE name = 'RED'
    )
) ;