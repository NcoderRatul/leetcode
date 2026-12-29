# Problem: Maximum Profit from Valid Topological Order in DAG
# Platform: LeetCode
# Difficulty: Hard
# URL: https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag/
# Runtime: 01s | Memory: 185.87MB
# Solved on: 2026-12-29
1class Solution:
2    def maxProfit(self, n: int, edges: list[list[int]], score: list[int]) -> int:
3        prereq = [0] * n
4        for u, v in edges:
5            prereq[v] |= 1 << u
6
7        size = 1 << n
8        dp = [-1] * size
9        dp[0] = 0
10
11        for mask in range(size):
12            cur = dp[mask]
13            if cur == -1:
14                continue
15            pos = mask.bit_count() + 1
16            for v in range(n):
17                if (mask >> v) & 1:
18                    continue
19                if (mask & prereq[v]) == prereq[v]:
20                    nxt = mask | (1 << v)
21                    candidate = cur + pos * score[v]
22                    if candidate > dp[nxt]:
23                        dp[nxt] = candidate
24
25        return dp[size - 1]
26