# Problem: Longest Increasing Subsequence II
# Platform: LeetCode
# Difficulty: Hard
# URL: https://leetcode.com/problems/longest-increasing-subsequence-ii/
# Runtime: 105

 S | Memory: 29.28MB
# Solved on: 2026-12-23
1from typing import List
2
3class Solution:
4    def lengthOfLIS(self, nums: List[int], k: int) -> int:
5        max_val = max(nums)
6        tree = [0] * (2 * (max_val + 1))
7        size = max_val + 1
8
9        def update(idx: int, val: int) -> None:
10            idx += size
11            if val > tree[idx]:
12                tree[idx] = val
13                while idx > 1:
14                    tree[idx >> 1] = max(tree[idx], tree[idx ^ 1])
15                    idx >>= 1
16
17        def query(left: int, right: int) -> int:
18            res = 0
19            left += size
20            right += size + 1
21            while left < right:
22                if left & 1:
23                    res = max(res, tree[left])
24                    left += 1
25                if right & 1:
26                    right -= 1
27                    res = max(res, tree[right])
28                left >>= 1
29                right >>= 1
30            return res
31
32        ans = 1
33        for x in nums:
34            left_bound = max(1, x - k)
35            right_bound = x - 1
36            
37            best_prev = query(left_bound, right_bound) if left_bound <= right_bound else 0
38            curr_len = best_prev + 1
39            
40            update(x, curr_len)
41            if curr_len > ans:
42                ans = curr_len
43
44        return ans
45