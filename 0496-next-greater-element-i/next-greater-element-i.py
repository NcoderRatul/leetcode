# Problem: #496 - Next Greater Element I
# Platform: LeetCode
# Difficulty: Easy
# URL: https://leetcode.com/problems/next-greater-element-i/
# Runtime: 2019s | Memory: 1531KB
# Solved on: 2026-12-03
1class Solution:
2    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
3        next_greater = {}
4        stack = []  
5
6        for num in nums2:
7            while stack and stack[-1] < num:
8                smaller_num = stack.pop()
9                next_greater[smaller_num] = num
10            stack.append(num)
11
12        return [next_greater.get(num, -1) for num in nums1]
13