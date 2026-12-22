# Problem: Minimum Deletions for At Most K Distinct Characters
# Platform: LeetCode
# Difficulty: Easy
# URL: https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/
# Runtime: 16
	s | Memory: 18.93MB
# Solved on: 2026-12-22
1from collections import Counter
2
3class Solution:
4    def minDeletion(self, s: str, k: int) -> int:
5        freq = Counter(s)
6        if len(freq) <= k:
7            return 0
8
9        counts = sorted(freq.values())
10        return sum(counts[:len(counts) - k])
11