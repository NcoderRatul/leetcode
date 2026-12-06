# Problem: #2097 - Valid Arrangement of Pairs
# Platform: LeetCode
# Difficulty: Hard
# URL: https://leetcode.com/problems/valid-arrangement-of-pairs/submissions/2210848322/
# Runtime: 109
	s
# Solved on: 2026-12-06
1from collections import defaultdict
2from typing import List
3
4
5class Solution:
6
7  def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
8    graph = defaultdict(list)
9    out_deg = defaultdict(int)
10    in_deg = defaultdict(int)
11
12    for u, v in pairs:
13      graph[u].append(v)
14      out_deg[u] += 1
15      in_deg[v] += 1
16
17    start = pairs[0][0]
18    for u in out_deg:
19      if out_deg[u] - in_deg[u] == 1:
20        start = u
21        break
22
23    stack = [start]
24    path = []
25
26    while stack:
27      u = stack[-1]
28      if graph[u]:
29        stack.append(graph[u].pop())
30      else:
31        path.append(stack.pop())
32
33    path.reverse()
34    return [[path[i], path[i + 1]] for i in range(len(path) - 1)]
35