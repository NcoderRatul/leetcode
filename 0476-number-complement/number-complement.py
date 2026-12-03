# Problem: #476 - Number Complement
# Platform: LeetCode
# Difficulty: Easy
# URL: https://leetcode.com/problems/number-complement/
# Runtime: 242S | Memory: 19.06MB
# Solved on: 2026-12-03
1class Solution:
2    def findComplement(self, num: int) -> int:
3        return num ^ ((1 << num.bit_length()) - 1)