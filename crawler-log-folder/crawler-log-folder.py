# Problem: Crawler Log Folder
# Platform: LeetCode
# Difficulty: Easy
# URL: https://leetcode.com/problems/crawler-log-folder/
# Runtime: 1S
# Solved on: 2026-12-18
1from typing import List
2
3class Solution:
4    def minOperations(self, logs: List[str]) -> int:
5        depth = 0
6        for op in logs:
7            if op == "../":
8                depth = max(0, depth - 1)
9            elif op != "./":
10                depth += 1
11        return depth
12