# Write your MySQL query statement below
SELECT n.product_id , n.first_year , s.quantity , s.price 
FROM (
    SELECT product_id , MIN(year) AS first_year
    FROM Sales
    GROUP BY product_id 
    ) AS n
JOIN Sales s 
ON n.first_year = s.year AND n.product_id = s.product_id;