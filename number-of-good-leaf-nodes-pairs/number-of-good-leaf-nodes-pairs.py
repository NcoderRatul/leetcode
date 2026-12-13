# Problem: Number of Good Leaf Nodes Pairs
# Platform: LeetCode
# Difficulty: Medium
# URL: https://leetcode.com/problems/number-of-good-leaf-nodes-pairs/
# Runtime: 10

 S | Memory: 19.84MB
# Solved on: 2026-12-13
1from typing import Optional
2
3
4# Definition for a binary tree node.
5# class TreeNode:
6#     def __init__(self, val=0, left=None, right=None):
7#         self.val = val
8#         self.left = left
9#         self.right = right
10class Solution:
11    def countPairs(self, root: Optional[TreeNode], distance: int) -> int:
12        ans = 0
13
14        def dfs(node: Optional[TreeNode]) -> list[int]:
15            nonlocal ans
16            if not node:
17                return [0] * (distance + 1)
18
19            if not node.left and not node.right:
20                counts = [0] * (distance + 1)
21                counts[0] = 1
22                return counts
23
24            left = dfs(node.left)
25            right = dfs(node.right)
26
27            for i in range(distance):
28                for j in range(distance):
29                    if i + j + 2 <= distance:
30                        ans += left[i] * right[j]
31
32            res = [0] * (distance + 1)
33            for d in range(distance):
34                res[d + 1] = left[d] + right[d]
35            return res
36
37        dfs(root)
38        return ans
39