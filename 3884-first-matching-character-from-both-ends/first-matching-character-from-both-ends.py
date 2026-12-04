# Problem: #3884 - First Matching Character From Both Ends
# Platform: LeetCode
# Difficulty: Easy
# URL: https://leetcode.com/problems/first-matching-character-from-both-ends/
# Runtime: 100
	s | Memory: 19.28MB
# Solved on: 2026-12-04
1class Solution:
2    def firstMatchingIndex(self, s: str) -> int:
3        n = len(s)
4        for i in range((n + 1) // 2):
5            if s[i] == s[n - i - 1]:
6                return i
7        return -1
8