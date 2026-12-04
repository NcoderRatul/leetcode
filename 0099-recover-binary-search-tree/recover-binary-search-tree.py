# Problem: #99 - Recover Binary Search Tree
# Platform: LeetCode
# Difficulty: Medium
# URL: https://leetcode.com/problems/recover-binary-search-tree/submissions/2209237937/
# Runtime: 47s
# Solved on: 2026-12-04
1# Definition for a binary tree node.
2# class TreeNode:
3#     def __init__(self, val=0, left=None, right=None):
4#         self.val = val
5#         self.left = left
6#         self.right = right
7class Solution:
8    def recoverTree(self, root: Optional[TreeNode]) -> None:
9        self.first = None
10        self.second = None
11        self.prev = TreeNode(float('-inf'))
12
13        def inorder(node):
14            if not node:
15                return
16            
17            inorder(node.left)
18            
19            if self.prev.val > node.val:
20                if not self.first:
21                    self.first = self.prev
22                self.second = node
23                
24            self.prev = node
25            inorder(node.right)
26
27        inorder(root)
28        self.first.val, self.second.val = self.second.val, self.first.val
29