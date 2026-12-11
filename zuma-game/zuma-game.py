# Problem: Zuma Game
# Platform: LeetCode
# Difficulty: Hard
# URL: https://leetcode.com/problems/zuma-game/
# Runtime: 9s | Memory: 29.36MB
# Solved on: 2026-12-11
1from collections import deque
2
3class Solution:
4    def findMinStep(self, board: str, hand: str) -> int:
5        def clean(s: str) -> str:
6            stack = []
7            for ch in s:
8                if stack and stack[-1][0] != ch and stack[-1][1] >= 3:
9                    stack.pop()
10                if stack and stack[-1][0] == ch:
11                    stack[-1][1] += 1
12                else:
13                    stack.append([ch, 1])
14            if stack and stack[-1][1] >= 3:
15                stack.pop()
16            return "".join(ch * count for ch, count in stack)
17
18        start_hand = "".join(sorted(hand))
19        queue = deque([(board, start_hand, 0)])
20        visited = {(board, start_hand)}
21
22        while queue:
23            curr_board, curr_hand, steps = queue.popleft()
24            if not curr_board:
25                return steps
26
27            for i in range(len(curr_board) + 1):
28                for j in range(len(curr_hand)):
29                    if j > 0 and curr_hand[j] == curr_hand[j - 1]:
30                        continue
31                    if i > 0 and curr_board[i - 1] == curr_hand[j]:
32                        continue
33
34                    pick = False
35                    if i < len(curr_board) and curr_board[i] == curr_hand[j]:
36                        pick = True
37                    elif 0 < i < len(curr_board) and curr_board[i - 1] == curr_board[i] and curr_board[i] != curr_hand[j]:
38                        pick = True
39
40                    if pick:
41                        next_board = clean(curr_board[:i] + curr_hand[j] + curr_board[i:])
42                        if not next_board:
43                            return steps + 1
44                        next_hand = curr_hand[:j] + curr_hand[j + 1:]
45                        if (next_board, next_hand) not in visited:
46                            visited.add((next_board, next_hand))
47                            queue.append((next_board, next_hand, steps + 1))
48
49        return -1
50