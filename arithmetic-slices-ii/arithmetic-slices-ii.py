# Problem: Arithmetic Slices II
# Platform: LeetCode
# Difficulty: Hard
# URL: https://leetcode.com/problems/arithmetic-slices-ii-subsequence/
# Runtime: 1

 S | Memory: 73.87MB
# Solved on: 2026-12-12
1from collections import defaultdict
2from typing import List
3
4
5class Solution:
6
7    def numberOfArithmeticSlices(self, nums: List[int]) -> int:
8        n = len(nums)
9        dp = [defaultdict(int) for _ in range(n)]
10        total_slices = 0
11
12        for i in range(n):
13            for j in range(i):
14                diff = nums[i] - nums[j]
15
16                count = dp[j][diff]
17                total_slices += count
18
19                dp[i][diff] += count + 1
20
21        return total_slices
22