# Problem: #712 - Minimum ASCII Delete Sum for Two Strings
# Platform: LeetCode
# Difficulty: Medium
# URL: https://leetcode.com/problems/minimum-ascii-delete-sum-for-two-strings/
# Runtime: 1000
	s | Memory: 23.63MB
# Solved on: 2026-12-03
1class Solution:
2    def minimumDeleteSum(self, s1: str, s2: str) -> int:
3        m, n = len(s1), len(s2)
4        f = [[0] * (n + 1) for _ in range(m + 1)]
5        for i in range(1, m + 1):
6            f[i][0] = f[i - 1][0] + ord(s1[i - 1])
7        for j in range(1, n + 1):
8            f[0][j] = f[0][j - 1] + ord(s2[j - 1])
9        for i in range(1, m + 1):
10            for j in range(1, n + 1):
11                if s1[i - 1] == s2[j - 1]:
12                    f[i][j] = f[i - 1][j - 1]
13                else:
14                    f[i][j] = min(
15                        f[i - 1][j] + ord(s1[i - 1]), f[i][j - 1] + ord(s2[j - 1])
16                    )
17        return f[m][n]