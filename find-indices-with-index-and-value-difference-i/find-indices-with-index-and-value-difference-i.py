# Problem: Find Indices With Index and Value Difference I
# Platform: LeetCode
# Difficulty: Easy
# URL: https://leetcode.com/problems/find-indices-with-index-and-value-difference-i/
# Runtime: 50

 S | Memory: 19.24MB
# Solved on: 2026-12-25
1from typing import List
2
3class Solution:
4    def findIndices(self, nums: List[int], indexDifference: int, valueDifference: int) -> List[int]:
5        min_idx = 0
6        max_idx = 0
7        
8        for j in range(indexDifference, len(nums)):
9            i = j - indexDifference
10            
11            if nums[i] < nums[min_idx]:
12                min_idx = i
13            if nums[i] > nums[max_idx]:
14                max_idx = i
15                
16            if abs(nums[j] - nums[min_idx]) >= valueDifference:
17                return [min_idx, j]
18            if abs(nums[j] - nums[max_idx]) >= valueDifference:
19                return [max_idx, j]
20                
21        return [-1, -1]
22