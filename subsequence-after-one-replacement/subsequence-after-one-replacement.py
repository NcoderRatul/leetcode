# Problem: Subsequence After One Replacement
# Platform: LeetCode
# Difficulty: Medium
# URL: https://leetcode.com/problems/subsequence-after-one-replacement/
# Runtime: 105
	s | Memory: 20.14MB
# Solved on: 2026-12-11
1class Solution:
2    def canMakeSubsequence(self, s: str, t: str) -> bool:
3        n = len(s)
4        i0 = 0  # matched count with 0 replacements
5        i1 = 0  # matched count with at most 1 replacement
6
7        for ch in t:
8            if i1 < n and s[i1] == ch:
9                i1 += 1
10            if i0 < n:
11                i1 = max(i1, i0 + 1)
12                if s[i0] == ch:
13                    i0 += 1
14            if i1 == n:
15                return True
16
17        return i1 == n
18