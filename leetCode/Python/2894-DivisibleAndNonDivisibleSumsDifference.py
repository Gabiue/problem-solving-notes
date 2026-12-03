# 2894. Divisible and Non-divisible Sums Difference (Easy)
# https://leetcode.com/problems/divisible-and-non-divisible-sums-difference/
# Return (sum of 1..n not divisible by m) - (sum of 1..n divisible by m).

class Solution:
    def differenceOfSums(self, n: int, m: int) -> int:
        dSum, ndSum = 0, 0

        for i in range(1, n + 1):
            if i % m == 0:
                dSum += i
            else:
                ndSum += i
        return ndSum - dSum
