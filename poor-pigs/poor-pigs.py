# Problem: Poor Pigs
# Platform: LeetCode
# Difficulty: Hard
# URL: https://leetcode.com/problems/poor-pigs/
# Runtime: 100

 S | Memory: 19.28MB
# Solved on: 2026-12-12
1class Solution:
2    def poorPigs(self, buckets: int, minutesToDie: int, minutesToTest: int) -> int:
3        states = minutesToTest // minutesToDie + 1
4        pigs = 0
5        while states ** pigs < buckets:
6            pigs += 1
7        return pigs
8