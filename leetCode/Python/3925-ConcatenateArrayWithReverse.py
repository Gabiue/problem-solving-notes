# 3925. Concatenate Array With Reverse (Easy)
# https://leetcode.com/problems/concatenate-array-with-reverse/
# Return an array of length 2n: nums followed by nums reversed.

class Solution:
    def concatWithReverse(self, nums: list[int]) -> list[int]:
        return nums + nums[::-1]
