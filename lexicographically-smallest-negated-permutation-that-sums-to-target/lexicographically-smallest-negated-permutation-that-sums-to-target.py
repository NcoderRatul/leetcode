# Problem: Lexicographically Smallest Negated Permutation that Sums to Target
# Platform: LeetCode
# Difficulty: Medium
# URL: https://leetcode.com/problems/lexicographically-smallest-negated-permutation-that-sums-to-target/
# Runtime: 1010

 S
# Solved on: 2026-12-26
        
        if abs(target) > total or (total - target) % 2 != 0:
            return []
        
        result = [0] * n
        left, right = 0, n - 1
        
        for i in range(n, 0, -1):
            max_remaining = (i - 1) * i // 2
            if target + i <= max_remaining:
                result[left] = -i
                left += 1
                target += i
            else:
                result[right] = i
                right -= 1
                target -= i
                
        return result
class Solution:
    def lexSmallestNegatedPerm(self, n: int, target: int) -> List[int]:
        total = n * (n + 1) // 2

from typing import List
