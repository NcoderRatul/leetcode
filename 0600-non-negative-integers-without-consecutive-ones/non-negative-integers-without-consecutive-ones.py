# Problem: #600 - Non-negative Integers without Consecutive Ones
# Platform: LeetCode
# Difficulty: Hard
# URL: https://leetcode.com/problems/non-negative-integers-without-consecutive-ones/
# Runtime: 5 s | Memory: 23.44MB
# Solved on: 2026-12-03
1class Solution:
2    def findIntegers(self, n: int) -> int:
3        @cache
4        def dfs(pos, pre, limit):
5            if pos <= 0:
6                return 1
7            up = a[pos] if limit else 1
8            ans = 0
9            for i in range(up + 1):
10                if pre == 1 and i == 1:
11                    continue
12                ans += dfs(pos - 1, i, limit and i == up)
13            return ans
14
15        a = [0] * 33
16        l = 0
17        while n:
18            l += 1
19            a[l] = n & 1
20            n >>= 1
21        return dfs(l, 0, True)