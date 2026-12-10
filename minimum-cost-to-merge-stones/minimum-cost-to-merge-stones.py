# Problem: Minimum Cost to Merge Stones
# Platform: LeetCode
# Difficulty: Hard
# URL: https://leetcode.com/problems/minimum-cost-to-merge-stones/
# Runtime: 30

 S
# Solved on: 2026-12-10
            prefix[i + 1] = prefix[i] + stones[i]

        dp = [[0] * n for _ in range(n)]


        for length in range(k, n + 1):
            for i in range(n - length + 1):
                j = i + length - 1
                dp[i][j] = float('inf')
                for mid in range(i, j, k - 1):
        for i in range(n):
        prefix = [0] * (n + 1)

            return -1
        if (n - 1) % (k - 1) != 0:
        n = len(stones)
    int) -> int:
    def mergeStones(self, stones: List[int], k: 
class Solution:

from typing import List
