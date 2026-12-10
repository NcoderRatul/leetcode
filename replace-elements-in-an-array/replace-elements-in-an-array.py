# Problem: Replace Elements in an Array
# Platform: LeetCode
# Difficulty: Medium
# URL: https://leetcode.com/problems/replace-elements-in-an-array/
# Runtime: 452S | Memory: 67.77MB
# Solved on: 2026-12-10
1from typing import List
2
3class Solution:
4    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
5        pos = {val: i for i, val in enumerate(nums)}
6        
7        for old_val, new_val in operations:
8            idx = pos.pop(old_val)
9            nums[idx] = new_val
10            pos[new_val] = idx
11            
12        return nums
13