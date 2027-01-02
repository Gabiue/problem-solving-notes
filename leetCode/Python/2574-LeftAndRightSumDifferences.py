# 2574. Left and Right Sum Differences (Easy)
# https://leetcode.com/problems/left-and-right-sum-differences/
# For each index, return the absolute difference between the sum of
# the elements to its left and the sum of the elements to its right.

class Solution:
    def leftRightDifference(self, nums: list[int]) -> list[int]:
        left = 0
        right = sum(nums)
        ans = []
        for x in nums:
            right -= x  # x is no longer to the right
            ans.append(abs(left - right))
            left += x  # x is to the left of the next one

        return ans
