# Problem: Maximum Product of Three Elements After One Replacement
# Platform: LeetCode
# Difficulty: Medium
# URL: https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/
# Runtime: 105

 S
# Solved on: 2026-12-12
1class Solution:
2    def maxProduct(self, nums: list[int]) -> int:
3        nums.sort()
4        a, b = nums[0], nums[1]
5        c, d = nums[-2], nums[-1]
6        x = 10**5
7        return max(a * b * x, c * d * x, a * d * -x)