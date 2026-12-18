# Problem: Minimum Cost to Divide Array Into Subarrays
# Platform: LeetCode
# Difficulty: Hard
# URL: https://leetcode.com/problems/minimum-cost-to-divide-array-into-subarrays/
# Runtime: 1000

 S
# Solved on: 2026-12-18
1class Solution:
2    def minimumCost(self, nums: list[int], cost: list[int], k: int) -> int:
3        n = len(nums)
4        pref_nums = [0] * (n + 1)
5        pref_cost = [0] * (n + 1)
6
7        for i in range(n):
8            pref_nums[i + 1] = pref_nums[i] + nums[i]
9            pref_cost[i + 1] = pref_cost[i] + cost[i]
10
11        dp = [float("inf")] * (n + 1)
12        dp[n] = 0
13
14        for i in range(n - 1, -1, -1):
15            suffix_cost = pref_cost[n] - pref_cost[i]
16            for j in range(i, n):
17                sub_cost = pref_cost[j + 1] - pref_cost[i]
18                cur = (
19                    pref_nums[j + 1] * sub_cost
20                    + k * suffix_cost
21                    + dp[j + 1]
22                )
23                if cur < dp[i]:
24                    dp[i] = cur
25
26        return dp[0]
27