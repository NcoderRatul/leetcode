# Problem: Best Time to Buy and Sell Stock with Cooldown
# Platform: LeetCode
# Difficulty: Medium
# URL: https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/
# Runtime: 1000

 S | Memory: 19.28MB
# Solved on: 2026-12-09
1from typing import List
2
3class Solution:
4    def maxProfit(self, prices: List[int]) -> int:
5        if not prices:
6            return 0
7
8        hold = -prices[0]
9        sold = 0
10        rest = 0
11
12        for price in prices[1:]:
13            prev_hold = hold
14            prev_sold = sold
15            prev_rest = rest
16
17            hold = max(prev_hold, prev_rest - price)
18            sold = prev_hold + price
19            rest = max(prev_rest, prev_sold)
20
21        return max(sold, rest)
22