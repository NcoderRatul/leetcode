# Problem: Longest Non
# Platform: LeetCode
# Difficulty: Medium
# URL: https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/
# Runtime: 2
s | Memory: 35.52MB
# Solved on: 2026-12-16
1class Solution:
2    def longestSubarray(self, nums: list[int]) -> int:
3        n = len(nums)
4        left = [1] * n
5        right = [1] * n
6        for i in range(1, n):
7            if nums[i] >= nums[i - 1]:
8                left[i] = left[i - 1] + 1
9        for i in range(n - 2, -1, -1):
10            if nums[i] <= nums[i + 1]:
11                right[i] = right[i + 1] + 1
12        ans = max(left)
13        for i in range(n):
14            a = 0 if i - 1 < 0 else left[i - 1]
15            b = 0 if i + 1 >= n else right[i + 1]
16            if i - 1 >= 0 and i + 1 < n and nums[i - 1] > nums[i + 1]:
17                ans = max(ans, a + 1, b + 1)
18            else:
19                ans = max(ans, a + b + 1)
20        return ans