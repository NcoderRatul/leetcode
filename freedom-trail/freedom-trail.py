# Problem: Freedom Trail
# Platform: LeetCode
# Difficulty: Hard
# URL: https://leetcode.com/problems/freedom-trail/
# Runtime: 1 s | Memory: 19.15MB
# Solved on: 2026-12-11
1from collections import defaultdict
2
3class Solution:
4    def findRotateSteps(self, ring: str, key: str) -> int:
5        n = len(ring)
6        char_indices = defaultdict(list)
7        for i, ch in enumerate(ring):
8            char_indices[ch].append(i)
9
10        dp = {0: 0}
11
12        for ch in key:
13            next_dp = {}
14            for next_idx in char_indices[ch]:
15                min_steps = float('inf')
16                for prev_idx, prev_steps in dp.items():
17                    diff = abs(prev_idx - next_idx)
18                    step_cost = min(diff, n - diff) + 1
19                    min_steps = min(min_steps, prev_steps + step_cost)
20                next_dp[next_idx] = min_steps
21            dp = next_dp
22
23        return min(dp.values())
24