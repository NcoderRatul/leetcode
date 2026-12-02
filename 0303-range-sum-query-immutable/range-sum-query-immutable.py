# Problem: #303 - Range Sum Query - Immutable
# Platform: LeetCode
# Difficulty: Easy
# URL: https://leetcode.com/problems/range-sum-query-immutable/
# Runtime: 693S | Memory: 22.61MB
# Solved on: 2026-12-02
1class NumArray:
2    def __init__(self, nums: list[int]):
3        self.prefix = [0] * (len(nums) + 1)
4        for i, num in enumerate(nums):
5            self.prefix[i + 1] = self.prefix[i] + num
6
7    def sumRange(self, left: int, right: int) -> int:
8        return self.prefix[right + 1] - self.prefix[left]
9