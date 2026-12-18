# Problem: Minimum Falling Path Sum II
# Platform: LeetCode
# Difficulty: Hard
# URL: https://leetcode.com/problems/minimum-falling-path-sum-ii/
# Runtime: 99

 S
# Solved on: 2026-12-18
      curr_min1 = float('inf')
      curr_min1_col = -1
      curr_min2 = float('inf')

      for col, val in enumerate(row):
        # Add prev_min2 if we are in the same column as prev_min1, else add prev_min1
        prev_best = prev_min2 if col == prev_min1_col else prev_min1
        curr_sum = val + prev_best

        # Update current row's smallest and second smallest sums
        if curr_sum < curr_min1:
          curr_min2 = curr_min1
          curr_min1 = curr_sum
          curr_min1_col = col
        elif curr_sum < curr_min2:
          curr_min2 = curr_sum

      prev_min1 = curr_min1
      prev_min1_col = curr_min1_col
      prev_min2 = curr_min2

    return prev_min1

