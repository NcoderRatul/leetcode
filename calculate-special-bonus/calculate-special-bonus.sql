-- Problem: Calculate Special Bonus
-- Platform: LeetCode
-- Difficulty: Easy
-- URL: https://leetcode.com/problems/calculate-special-bonus/
-- Runtime: 193S
-- Solved on: 2026-12-16

SELECT
    employee_id,
    CASE WHEN employee_id % 2 !=0 AND name NOT LIKE 'M%' THEN salary
         ELSE 0 END AS bonus
FROM Employees
ORDER BY employee_id;
