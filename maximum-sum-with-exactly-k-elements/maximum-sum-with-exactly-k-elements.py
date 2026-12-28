# Problem: Maximum Sum With Exactly K Elements
# Platform: LeetCode
# Difficulty: Easy
# URL: https://leetcode.com/problems/maximum-sum-with-exactly-k-elements/
# Runtime: 0s | Memory: 19.18MB
# Solved on: 2026-12-28
1class Solution:
2    def maximizeSum(self, nums: list[int], k: int) -> int:
3        x = max(nums)
4        return k * x + k * (k - 1) // 2