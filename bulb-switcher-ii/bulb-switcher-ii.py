# Problem: Bulb Switcher II
# Platform: LeetCode
# Difficulty: Medium
# URL: https://leetcode.com/problems/bulb-switcher-ii/
# Runtime: 1000

 S | Memory: 19.36MB
# Solved on: 2026-12-25
if (presses === 0) return 1;
if (n === 1) return 2;
if (n === 2 && presses === 1) return 3;
if (n === 2 || presses === 1) return 4;
if (presses === 2) return 7;
if (presses > 2) return 8;