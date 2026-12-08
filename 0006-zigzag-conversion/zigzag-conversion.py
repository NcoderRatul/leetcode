# Problem: #6 - Zigzag Conversion
# Platform: LeetCode
# Difficulty: Medium
# URL: https://leetcode.com/problems/zigzag-conversion/
# Runtime: 1000
	s | Memory: 18.92MB
# Solved on: 2026-12-08
1class Solution:
2    def convert(self, s: str, numRows: int) -> str:
3        if numRows == 1 or numRows >= len(s):
4            return s
5
6        rows = [""] * numRows
7        curr_row = 0
8        going_down = False
9
10        for char in s:
11            rows[curr_row] += char
12            # Reverse direction at the top or bottom row
13            if curr_row == 0 or curr_row == numRows - 1:
14                going_down = not going_down
15            curr_row += 1 if going_down else -1
16
17        return "".join(rows)
18
19