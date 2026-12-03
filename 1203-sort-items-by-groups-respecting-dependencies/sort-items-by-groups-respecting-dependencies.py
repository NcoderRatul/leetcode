# Problem: #1203 - Sort Items by Groups Respecting Dependencies
# Platform: LeetCode
# Difficulty: Hard
# URL: https://leetcode.com/problems/sort-items-by-groups-respecting-dependencies/
# Runtime: 1s | Memory: 44.78MB
# Solved on: 2026-12-03
1from collections import defaultdict, deque
2
3
4class Solution:
5
6    def sortItems(
7        self, n: int, m: int, group: list[int], beforeItems: list[list[int]]
8    ) -> list[int]:
9        for i in range(n):
10            if group[i] == -1:
11                group[i] = m
12                m += 1
13
14        item_graph = defaultdict(list)
15        item_indegree = [0] * n
16
17        group_graph = defaultdict(set)
18        group_indegree = [0] * m
19
20        for curr in range(n):
21            for prev in beforeItems[curr]:
22                item_graph[prev].append(curr)
23                item_indegree[curr] += 1
24
25                g_prev, g_curr = group[prev], group[curr]
26                if g_prev != g_curr and g_curr not in group_graph[g_prev]:
27                    group_graph[g_prev].add(g_curr)
28                    group_indegree[g_curr] += 1
29
30        def topo_sort(nodes: int, graph: dict, indegree: list[int]) -> list[int]:
31            queue = deque([i for i in range(nodes) if indegree[i] == 0])
32            order = []
33            while queue:
34                u = queue.popleft()
35                order.append(u)
36                for v in graph[u]:
37                    indegree[v] -= 1
38                    if indegree[v] == 0:
39                        queue.append(v)
40            return order if len(order) == nodes else []
41
42        sorted_items = topo_sort(n, item_graph, item_indegree)
43        if not sorted_items:
44            return []
45
46        sorted_groups = topo_sort(m, group_graph, group_indegree)
47        if not sorted_groups:
48            return []
49
50        grouped_items = defaultdict(list)
51        for item in sorted_items:
52            grouped_items[group[item]].append(item)
53
54        result = []
55        for g in sorted_groups:
56            result.extend(grouped_items[g])
57
58        return result
59