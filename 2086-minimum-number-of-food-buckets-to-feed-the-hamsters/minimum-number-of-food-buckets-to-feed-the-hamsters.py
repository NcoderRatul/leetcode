# Problem: #2086 - Minimum Number of Food Buckets to Feed the Hamsters
# Platform: LeetCode
# Difficulty: Medium
# URL: https://leetcode.com/problems/minimum-number-of-food-buckets-to-feed-the-hamsters/
# Runtime: 441S | Memory: 19.67MB
# Solved on: 2026-12-07
1class Solution:
2    def minimumBuckets(self, hamsters: str) -> int:
3        n = len(hamsters)
4        buckets = 0
5        i = 0
6
7        while i < n:
8            if hamsters[i] == 'H':
9                if i + 1 < n and hamsters[i + 1] == '.':
10                    buckets += 1
11                    if i + 2 < n and hamsters[i + 2] == 'H':
12                        i += 3
13                        continue
14                elif i > 0 and hamsters[i - 1] == '.':
15                    buckets += 1
16                else:
17                    return -1
18            i += 1
19
20        return buckets
21