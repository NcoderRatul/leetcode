# Problem: Destination City
# Platform: LeetCode
# Difficulty: Easy
# URL: https://leetcode.com/problems/destination-city/
# Runtime: 1S
# Solved on: 2026-12-18
1class Solution:
2    def destCity(self, paths: list[list[str]]) -> str:
3        starts = {a for a, _ in paths}
4        return next(b for _, b in paths if b not in starts)
5
6