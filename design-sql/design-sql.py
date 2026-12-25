# Problem: Design SQL
# Platform: LeetCode
# Difficulty: Medium
# URL: https://leetcode.com/problems/design-sql/
# Runtime: 37s | Memory: 36.54MB
# Solved on: 2026-12-25
1from typing import List
2
3
4class SQL:
5
6    def __init__(self, names: List[str], columns: List[int]):
7        self.tables = {}
8        for name, col_count in zip(names, columns):
9            self.tables[name] = {
10                "cols": col_count,
11                "next_id": 1,
12                "rows": {},  # Maps rowId -> List[str]
13            }
14
15    def ins(self, name: str, row: List[str]) -> bool:
16        if name not in self.tables:
17            return False
18
19        table = self.tables[name]
20        if len(row) != table["cols"]:
21            return False
22
23        row_id = table["next_id"]
24        table["rows"][row_id] = row
25        table["next_id"] += 1
26        return True
27
28    def rmv(self, name: str, rowId: int) -> None:
29        if name in self.tables:
30            self.tables[name]["rows"].pop(rowId, None)
31
32    def sel(self, name: str, rowId: int, columnId: int) -> str:
33        if name not in self.tables:
34            return "<null>"
35
36        table = self.tables[name]
37        if rowId not in table["rows"] or not (1 <= columnId <= table["cols"]):
38            return "<null>"
39
40        return table["rows"][rowId][columnId - 1]
41
42    def exp(self, name: str) -> List[str]:
43        if name not in self.tables:
44            return []
45
46        result = []
47        for row_id, row in self.tables[name]["rows"].items():
48            result.append(f"{row_id}," + ",".join(row))
49        return result
50