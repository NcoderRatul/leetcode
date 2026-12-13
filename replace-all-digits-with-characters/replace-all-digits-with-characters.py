# Problem: Replace All Digits with Characters
# Platform: LeetCode
# Difficulty: Easy
# URL: https://leetcode.com/problems/replace-all-digits-with-characters/
# Runtime: 100
	s | Memory: 19.23MB
# Solved on: 2026-12-13
1class Solution:
2    def replaceDigits(self, s: str) -> str:
3        chars = list(s)
4        
5        for i in range(1, len(chars), 2):
6            # Shift the previous character by the digit at chars[i]
7            shifted_char = chr(ord(chars[i - 1]) + int(chars[i]))
8            chars[i] = shifted_char
9            
10        return "".join(chars)
11