# Problem: Total Appeal of A String
# Platform: LeetCode
# Difficulty: Hard
# URL: https://leetcode.com/problems/total-appeal-of-a-string/
# Runtime: 105
	s | Memory: 19.68MB
# Solved on: 2026-12-23
1class Solution:
2    def appealSum(self, s: str) -> int:
3        n = len(s)
4        last = [-1] * 26
5        total = 0
6
7        for i, ch in enumerate(s):
8            idx = ord(ch) - ord('a')
9            total += (i - last[idx]) * (n - i)
10            last[idx] = i
11
12        return total
13