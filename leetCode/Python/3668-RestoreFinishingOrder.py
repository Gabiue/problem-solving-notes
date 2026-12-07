# 3668. Restore Finishing Order (Easy)
# https://leetcode.com/problems/restore-finishing-order/
# Given the race finishing order and the IDs of your friends,
# return your friends' IDs in the order they finished.

class Solution:
    def recoverOrder(self, order: list[int], friends: list[int]) -> list[int]:
        friend_set = set(friends)  # O(1) "is this a friend?" checks
        return [x for x in order if x in friend_set]
