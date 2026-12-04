# Problem: #46 - Permutations
# Platform: LeetCode
# Difficulty: Medium
# URL: https://leetcode.com/problems/permutations/
# Runtime: 13810S
# Solved on: 2026-12-04
1from typing import List
2
3class Solution:
4    def permute(self, nums: List[int]) -> List[List[int]]:
5        res = []
6        used = [False] * len(nums)
7
8        def backtrack(path):
9            if len(path) == len(nums):
10                res.append(path[:])
11                return
12
13            for i in range(len(nums)):
14                if not used[i]:
15                    used[i] = True
16                    path.append(nums[i])
17
18                    backtrack(path)
19
20                    path.pop()
21                    used[i] = False
22
23        backtrack([])
24        return res
25