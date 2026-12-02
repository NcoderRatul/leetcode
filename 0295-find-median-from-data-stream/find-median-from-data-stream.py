# Problem: #295 - Find Median from Data Stream
# Platform: LeetCode
# Difficulty: Hard
# URL: https://leetcode.com/problems/find-median-from-data-stream/
# Runtime: 1284Ms | Memory: 41.88MB
# Solved on: 2026-12-02
1import heapq
2
3
4class MedianFinder:
5
6    def __init__(self):
7        self.low = []
8        self.high = []
9
10    def addNum(self, num: int) -> None:
11        heapq.heappush(self.low, -num)
12
13        if self.low and self.high and (-self.low[0] > self.high[0]):
14            val = -heapq.heappop(self.low)
15            heapq.heappush(self.high, val)
16
17        if len(self.low) > len(self.high) + 1:
18            val = -heapq.heappop(self.low)
19            heapq.heappush(self.high, val)
20        elif len(self.high) > len(self.low):
21            val = heapq.heappop(self.high)
22            heapq.heappush(self.low, -val)
23
24    def findMedian(self) -> float:
25        if len(self.low) > len(self.high):
26            return float(-self.low[0])
27        return (-self.low[0] + self.high[0]) / 2.0
28