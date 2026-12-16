# Problem: Check if Point Is Reachable
# Platform: LeetCode
# Difficulty: Hard
# URL: https://leetcode.com/problems/check-if-point-is-reachable/
# Runtime: 109

 S | Memory: 19.06MB
# Solved on: 2026-12-16
    x, y = 1, 1

    while tx > x and ty > y:
        if tx >= ty:
            tx %= ty
        elif tx < ty:
            ty %= tx
    
    if tx == x and ty >= y:
        return ((ty + y) % tx == 0) or (ty == 2 * tx)

    if ty == y and tx >= x:
        return ((tx + x) % ty == 0) or (tx == 2 * ty)

    return False               