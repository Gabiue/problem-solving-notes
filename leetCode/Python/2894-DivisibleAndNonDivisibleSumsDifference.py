# 2894. Divisible and Non-divisible Sums Difference (Easy)
# https://leetcode.com/problems/divisible-and-non-divisible-sums-difference/
# Return (sum of 1..n not divisible by m) - (sum of 1..n divisible by m).

class Solution:
    def differenceOfSums(self, n: int, m: int) -> int:
        total = n * (n + 1) // 2      # 1 + 2 + ... + n
        k = n // m                    # how many multiples of m are <= n
        div = m * k * (k + 1) // 2    # m + 2m + ... + km
        return total - 2 * div        # (total - div) - div
