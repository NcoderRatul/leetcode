# Problem: Select K Disjoint Special Substrings
# Platform: LeetCode
# Difficulty: Medium
# URL: https://leetcode.com/problems/select-k-disjoint-special-substrings/submissions/2225299414/
# Runtime: 26
	s
# Solved on: 2026-12-26
class Solution:
    def maxSubstringLength(self, s: str, k: int) -> bool:
        d = defaultdict(lambda: [float('inf'), float('-inf')])

        for i, j in enumerate(s):
            d[j][0] = min(d[j][0], i)
            d[j][1] = max(d[j][1], i)

        index = list(d.values())
        index.sort(key=lambda a: a[1])

        print(index)

        total = 0
        prev = None

        if len(s) > 51:
            print(s[51])

        for i, j in index:
            if prev is None or prev[1] < i:
                total += 1
                prev = [i, j] 

        print(total)
        return total >= k 