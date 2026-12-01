# Problem: #1201 - Ugly Number III
# Platform: LeetCode
# Difficulty: Medium
# URL: https://leetcode.com/problems/ugly-number-iii/
# Runtime: 861S | Memory: 19.07MB
# Solved on: 2026-12-01
1import math
2
3
4class Solution:
5
6    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
7        ab = math.lcm(a, b)
8        bc = math.lcm(b, c)
9        ac = math.lcm(a, c)
10        abc = math.lcm(a, b, c)
11
12        def count(x: int) -> int:
13            return (
14                (x // a)
15                + (x // b)
16                + (x // c)
17                - (x // ab)
18                - (x // bc)
19                - (x // ac)
20                + (x // abc)
21            )
22
23        left, right = 1, 2 * 10**9
24        while left < right:
25            mid = left + (right - left) // 2
26            if count(mid) < n:
27                left = mid + 1
28            else:
29                right = mid
30
31        return left
32