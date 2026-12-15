# Problem: Find All Groups of Farmland
# Platform: LeetCode
# Difficulty: Medium
# URL: https://leetcode.com/problems/find-all-groups-of-farmland/
# Runtime: 1S | Memory: 33.42MB
# Solved on: 2026-12-15
1class Solution:
2    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
3        m, n = len(land), len(land[0])
4        ans = []
5        for i in range(m):
6            j = 0
7            while j < n:
8                if land[i][j] == 0:
9                    j += 1
10                    continue
11                y = j
12                while y + 1 < n and land[i][y + 1] == 1:
13                    y += 1
14                if i == 0 or land[i - 1][j] == 0:
15                    x = i
16                    while x + 1 < m and land[x + 1][j] == 1:
17                        x += 1
18                    ans.append([i, j, x, y])
19                j = y + 1
20        return ans