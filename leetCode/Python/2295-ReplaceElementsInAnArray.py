# 2295. Replace Elements in an Array (Medium)
# https://leetcode.com/problems/replace-elements-in-an-array/
# Given an array of distinct numbers, apply each operation [old, new]
# by replacing the value old with new. Return the final array.

class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        pos = {v: i for i, v in enumerate(nums)}  # value -> index
        for old, new in operations:
            i = pos.pop(old)
            nums[i] = new
            pos[new] = i
        return nums
