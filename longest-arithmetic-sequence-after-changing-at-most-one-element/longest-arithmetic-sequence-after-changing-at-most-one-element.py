# Problem: Longest Arithmetic Sequence After Changing At Most One Element
# Platform: LeetCode
# Difficulty: Medium
# URL: https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/
# Runtime: 105

 S | Memory: 38.92MB
# Solved on: 2026-12-17
1class Solution:
2    def longestArithmetic(self, nums: list[int]) -> int:
3        n = len(nums)
4        d = [0] * n
5        for i in range(1, n):
6            d[i] = nums[i] - nums[i - 1]
7
8        f = [2] * n
9        g = [2] * n
10        f[0] = g[n - 1] = 1
11        for i in range(2, n):
12            if d[i] == d[i - 1]:
13                f[i] = f[i - 1] + 1
14        for i in range(n - 3, -1, -1):
15            if d[i + 1] == d[i + 2]:
16                g[i] = g[i + 1] + 1
17
18        ans = 3
19        for i in range(n):
20            ans = max(ans, f[i], g[i])
21            if i > 0:
22                ans = max(ans, f[i - 1] + 1)
23            if i + 1 < n:
24                ans = max(ans, g[i + 1] + 1)
25            if 0 < i < n - 1:
26                diff = nums[i + 1] - nums[i - 1]
27                if diff % 2 == 0:
28                    diff //= 2
29                    k = 3
30                    if i > 1 and diff == d[i - 1]:
31                        k += f[i - 1] - 1
32                    if i < n - 2 and diff == d[i + 2]:
33                        k += g[i + 1] - 1
34                    ans = max(ans, k)
35        return ans