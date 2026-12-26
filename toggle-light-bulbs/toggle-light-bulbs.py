# Problem: Toggle Light Bulbs
# Platform: LeetCode
# Difficulty: Easy
# URL: https://leetcode.com/problems/toggle-light-bulbs/
# Runtime: 100

 S | Memory: 19.22MB
# Solved on: 2026-12-26
1class Solution:
2    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
3        state = [0] * 101
4        for x in bulbs:
5            state[x] ^= 1
6        return [i for i in range(1, 101) if state[i]]
7