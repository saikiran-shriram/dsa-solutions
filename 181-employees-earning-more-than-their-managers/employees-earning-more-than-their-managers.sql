# Write your MySQL query statement below
SELECT e.name as Employee
FROM Employee as e
WHERE e.salary > (
    SELECT salary 
    FROM Employee as m 
    WHERE e.managerId = m.id 
) ;