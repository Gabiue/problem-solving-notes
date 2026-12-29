# 1512. Number of Good Pairs (Easy)
# https://leetcode.com/problems/number-of-good-pairs/
# A pair (i, j) is good if nums[i] == nums[j] and i < j.
# Return the number of good pairs.

class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        total = 0
        for i in range(len(nums)):
            for j in range(len(nums)):
                if nums[i] == nums[j] and i < j:
                    total += 1

        return total
