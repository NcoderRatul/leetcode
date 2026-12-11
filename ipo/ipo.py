# Problem: IPO
# Platform: LeetCode
# Difficulty: Hard
# URL: https://leetcode.com/problems/ipo/
# Runtime: 109

 S | Memory: 45.12MB
# Solved on: 2026-12-11
1import heapq
2
3class Solution:
4    def findMaximizedCapital(self, k: int, w: int, profits: list[int], capital: list[int]) -> int:
5        projects = sorted(zip(capital, profits))
6        max_heap = []
7        idx = 0
8        n = len(projects)
9
10        for _ in range(k):
11            while idx < n and projects[idx][0] <= w:
12                heapq.heappush(max_heap, -projects[idx][1])
13                idx += 1
14
15            if not max_heap:
16                break
17
18            w += -heapq.heappop(max_heap)
19
20        return w
21