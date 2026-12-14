# Problem: Count Fertile Pyramids in a Land
# Platform: LeetCode
# Difficulty: Hard
# URL: https://leetcode.com/problems/count-fertile-pyramids-in-a-land/
# Runtime: 35S
# Solved on: 2026-12-14

            for i in range(m - 2, -1, -1):
                for j in range(1, n - 1):
                    if dp[i][j] == 1:
                        dp[i][j] = (
                            1
                            + min(
                                dp[i + 1][j - 1],
                                dp[i + 1][j],
                                dp[i + 1][j + 1],
                            )
                        )
                        total += dp[i][j] - 1

            return total
            total = 0
            dp = [row[:] for row in mat]
            m, n = len(mat), len(mat[0])
    def countPyramids(self, grid: List[List[int]]) -> int:
        def count_regular(mat: List[List[int]]) -> int:
class Solution:


from typing import List
