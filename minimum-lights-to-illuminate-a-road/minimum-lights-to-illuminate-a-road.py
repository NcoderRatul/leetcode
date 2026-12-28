# Problem: Minimum Lights to Illuminate a Road
# Platform: LeetCode
# Difficulty: Medium
# URL: https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/
# Runtime: 3S
# Solved on: 2026-12-28
1class Solution:
2    def minLights(self, lights: list[int]) -> int:
3        n = len(lights)
4        d = [0] * n
5        for i, v in enumerate(lights):
6            if v > 0:
7                l = max(0, i - v)
8                r = min(n - 1, i + v)
9                d[l] += 1
10                if r + 1 < n:
11                    d[r + 1] -= 1
12        s = cnt = 0
13        ans = 0
14        for x in d:
15            s += x
16            if s == 0:
17                cnt += 1
18            else:
19                ans += (cnt + 2) // 3
20                cnt = 0
21        ans += (cnt + 2) // 3
22        return ans