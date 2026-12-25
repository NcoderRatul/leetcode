# Problem: Minimum Sum of Mountain Triplets II
# Platform: LeetCode
# Difficulty: Medium
# URL: https://leetcode.com/problems/minimum-sum-of-mountain-triplets-ii/
# Runtime: 9 s | Memory: 34.49MB
# Solved on: 2026-12-25
1from typing import List
2
3
4class Solution:
5
6  def minimumSum(self, nums: List[int]) -> int:
7    n = len(nums)
8    if n < 3:
9      return -1
10
11    left_min = [0] * n
12    left_min[0] = nums[0]
13    for i in range(1, n):
14      left_min[i] = min(left_min[i - 1], nums[i - 1])
15
16    right_min = [0] * n
17    right_min[n - 1] = nums[n - 1]
18    for i in range(n - 2, -1, -1):
19      right_min[i] = min(right_min[i + 1], nums[i + 1])
20
21    ans = float('inf')
22    for j in range(1, n - 1):
23      if left_min[j] < nums[j] and right_min[j] < nums[j]:
24        ans = min(ans, left_min[j] + nums[j] + right_min[j])
25
26    return ans if ans != float('inf') else -1
27