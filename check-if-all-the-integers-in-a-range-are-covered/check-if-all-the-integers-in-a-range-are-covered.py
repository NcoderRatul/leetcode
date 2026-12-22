# Problem: Check if All the Integers in a Range Are Covered
# Platform: LeetCode
# Difficulty: Easy
# URL: https://leetcode.com/problems/check-if-all-the-integers-in-a-range-are-covered/
# Runtime: 50

 S | Memory: 19.26MB
# Solved on: 2026-12-22
1from typing import List
2
3
4class Solution:
5
6  def isCovered(self, ranges: List[List[int]], left: int, right: int) -> bool:
7    # Constraints state values are up to 50; size 52 safely handles end + 1
8    diff = [0] * 52
9
10    for start, end in ranges:
11      diff[start] += 1
12      diff[end + 1] -= 1
13
14    overlaps = 0
15    for i in range(1, right + 1):
16      overlaps += diff[i]
17      if i >= left and overlaps <= 0:
18        return False
19
20    return True
21