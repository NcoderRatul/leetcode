# Problem: #224 - Basic Calculator
# Platform: LeetCode
# Difficulty: Hard
# URL: https://leetcode.com/problems/basic-calculator/
# Runtime: 105
	s | Memory: 20.07MB
# Solved on: 2026-12-01
1class Solution:
2    def calculate(self, s: str) -> int:
3        stack = []
4        result = 0
5        current_number = 0
6        sign = 1  
7        
8        for char in s:
9            if char.isdigit():
10                current_number = current_number * 10 + int(char)
11                
12            elif char in ['+', '-']:
13                result += sign * current_number
14                current_number = 0
15                sign = 1 if char == '+' else -1
16                
17            elif char == '(':
18                stack.append(result)
19                stack.append(sign)
20                result = 0
21                sign = 1
22                
23            elif char == ')':
24                result += sign * current_number
25                current_number = 0
26                result *= stack.pop()
27                result += stack.pop()
28                
29        return result + (sign * current_number)
30