# 1920. Build Array from Permutation (Easy)
# https://leetcode.com/problems/build-array-from-permutation/
# Given a permutation of 0..n-1, build ans where ans[i] = nums[nums[i]]
# (use each value as an index back into the same array).

class Solution:
    def buildArray(self, nums: list[int]) -> list[int]:
        ans = []
        for i in range(len(nums)):
            ans.append(nums[nums[i]])

        return ans
