# Problem: #1202 - Smallest String With Swaps
# Platform: LeetCode
# Difficulty: Medium
# URL: https://leetcode.com/problems/smallest-string-with-swaps/
# Runtime: 3110s | Memory: 43.39MB
# Solved on: 2026-12-02
1from collections import defaultdict
2
3
4class Solution:
5    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
6        n = len(s)
7        parent = list(range(n))
8
9        def find(x: int) -> int:
10            while parent[x] != x:
11                parent[x] = parent[parent[x]]
12                x = parent[x]
13            return x
14
15        def union(a: int, b: int) -> None:
16            ra, rb = find(a), find(b)
17            if ra != rb:
18                parent[rb] = ra
19
20        for a, b in pairs:
21            union(a, b)
22
23        groups: dict[int, list[str]] = defaultdict(list)
24        for i, ch in enumerate(s):
25            groups[find(i)].append(ch)
26
27        for chars in groups.values():
28            chars.sort(reverse=True)
29
30        result = []
31        for i in range(n):
32            result.append(groups[find(i)].pop())
33
34        return "".join(result)
35