# 1357. Apply Discount Every n Orders (Medium)
# https://leetcode.com/problems/apply-discount-every-n-orders/
# Design a cashier that totals each customer's bill from a price list
# and gives a percentage discount to every nth customer.

class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.prices = dict(zip(products, prices))  # product id -> price
        self.customers = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customers += 1

        bill = 0
        for i in range(len(product)):
            bill += self.prices[product[i]] * amount[i]

        if self.customers % self.n == 0:  # every nth customer gets the discount
            return bill * (100 - self.discount) / 100
        return float(bill)
