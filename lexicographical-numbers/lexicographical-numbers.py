# Problem: Lexicographical Numbers
# Platform: LeetCode
# Difficulty: Medium
# URL: https://leetcode.com/problems/lexicographical-numbers/
# Runtime: 104

 S | Memory: 22.45MB
# Solved on: 2026-12-11
1class Solution:
2    def lexicalOrder(self, n: int) -> list[int]:
3        res = []
4        curr = 1
5
6        for _ in range(n):
7            res.append(curr)
8            if curr * 10 <= n:
9                curr *= 10
10            else:
11                while curr % 10 == 9 or curr + 1 > n:
12                    curr //= 10
13                curr += 1
14
15        return res
16