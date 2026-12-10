# Problem: Minimum Domino Rotations For Equal Row
# Platform: LeetCode
# Difficulty: Medium
# URL: https://leetcode.com/problems/minimum-domino-rotations-for-equal-row/
# Runtime: 6

 S | Memory: 20.38MB
# Solved on: 2026-12-10
1class Solution:
2    def minDominoRotations(self, tops: list[int], bottoms: list[int]) -> int:
3        n = len(tops)
4        ans = float("inf")
5
6        for target in (tops[0], bottoms[0]):
7            top_matches = 0
8            bot_matches = 0
9            possible = True
10
11            for i in range(n):
12                if tops[i] != target and bottoms[i] != target:
13                    possible = False
14                    break
15                if tops[i] == target:
16                    top_matches += 1
17                if bottoms[i] == target:
18                    bot_matches += 1
19
20            if possible:
21                rotations = min(n - top_matches, n - bot_matches)
22                ans = min(ans, rotations)
23
24        return -1 if ans == float("inf") else ans
25