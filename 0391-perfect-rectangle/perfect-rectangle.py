# Problem: #391 - Perfect Rectangle
# Platform: LeetCode
# Difficulty: Hard
# URL: https://leetcode.com/problems/perfect-rectangle/
# Runtime: 105

 S | Memory: 25.72MB
# Solved on: 2026-12-02
1class Solution:
2    def isRectangleCover(self, rectangles: list[list[int]]) -> bool:
3        area = 0
4        minX, minY = rectangles[0][0], rectangles[0][1]
5        maxX, maxY = rectangles[0][2], rectangles[0][3]
6        cnt = defaultdict(int)
7
8        for r in rectangles:
9            area += (r[2] - r[0]) * (r[3] - r[1])
10
11            minX = min(minX, r[0])
12            minY = min(minY, r[1])
13            maxX = max(maxX, r[2])
14            maxY = max(maxY, r[3])
15
16            cnt[(r[0], r[1])] += 1
17            cnt[(r[0], r[3])] += 1
18            cnt[(r[2], r[3])] += 1
19            cnt[(r[2], r[1])] += 1
20
21        if (
22            area != (maxX - minX) * (maxY - minY)
23            or cnt[(minX, minY)] != 1
24            or cnt[(minX, maxY)] != 1
25            or cnt[(maxX, maxY)] != 1
26            or cnt[(maxX, minY)] != 1
27        ):
28            return False
29
30        del cnt[(minX, minY)], cnt[(minX, maxY)], cnt[(maxX, maxY)], cnt[(maxX, minY)]
31
32        return all(c == 2 or c == 4 for c in cnt.values())