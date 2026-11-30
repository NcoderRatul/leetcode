# Problem: Apply Discount Every n Orders
# Platform: LeetCode
# Difficulty: Medium
# URL: https://leetcode.com/problems/apply-discount-every-n-orders/
# Runtime: 27ms | Memory: 30.97MB
# Solved on: 2026-11-30
1class Cashier:
2    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
3        self.n = n
4        self.discount = discount
5        self.price_map = dict(zip(products, prices))
6        self.customer_count = 0
7
8    def getBill(self, product: list[int], amount: list[int]) -> float:
9        self.customer_count += 1
10        subtotal = sum(self.price_map[p] * a for p, a in zip(product, amount))
11        
12        if self.customer_count % self.n == 0:
13            return subtotal * ((100 - self.discount) / 100.0)
14        return float(subtotal)
15