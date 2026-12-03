# Problem: #1030 - Matrix Cells in Distance Order
# Platform: LeetCode
# Difficulty: Easy
# URL: https://leetcode.com/problems/matrix-cells-in-distance-order/
# Runtime: 12ms | Memory: 21.10MB
# Solved on: 2026-12-03
1class Solution:
2    def allCellsDistOrder(self, rows: int, cols: int, rCenter: int, cCenter: int) -> list[list[int]]:
3        cells = [[r, c] for r in range(rows) for c in range(cols)]
4        cells.sort(key=lambda cell: abs(cell[0] - rCenter) + abs(cell[1] - cCenter))
5        return cells
6