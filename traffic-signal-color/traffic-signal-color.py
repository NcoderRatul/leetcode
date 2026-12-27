# Problem: Traffic Signal Color
# Platform: LeetCode
# Difficulty: Easy
# URL: https://leetcode.com/problems/traffic-signal-color/
# Runtime: 1000

 S | Memory: 19.12MB
# Solved on: 2026-12-27
1class Solution:
2    def trafficSignal(self, timer: int) -> str:
3        if timer == 0:
4            return "Green"
5        if timer == 30:
6            return "Orange"
7        if 30 < timer <= 90:
8            return "Red"
9        return "Invalid"