# Problem: Longest Alternating Subarray
# Platform: LeetCode
# Difficulty: Easy
# URL: https://leetcode.com/problems/longest-alternating-subarray/
# Runtime: 104

 S | Memory: 19.10MB
# Solved on: 2026-12-15
1class Solution:
2    def alternatingSubarray(self, nums: list[int]) -> int:
3        best = -1
4        start = -1
5
6        for i in range(1, len(nums)):
7            if start != -1 and nums[i] == nums[start] + ((i - start) % 2):
8                best = max(best, i - start + 1)
9            elif nums[i] == nums[i - 1] + 1:
10                start = i - 1
11                best = max(best, 2)
12            else:
13                start = -1
14
15        return best
16