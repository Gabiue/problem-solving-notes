# 2076. Process Restricted Friend Requests (Hard)
# https://leetcode.com/problems/process-restricted-friend-requests/
# Process friend requests in order; a request succeeds unless it would put
# a restricted pair in the same friend group (directly or indirectly).

class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        parent = list(range(n))  # union-find: each person starts as their own group

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]  # path halving keeps the trees flat
                x = parent[x]
            return x

        result = []
        for u, v in requests:
            pu, pv = find(u), find(v)
            if pu == pv:
                result.append(True)  # already in the same group
                continue
            # merging is only allowed if no restricted pair sits across these two groups
            ok = all({find(x), find(y)} != {pu, pv} for x, y in restrictions)
            if ok:
                parent[pu] = pv
            result.append(ok)
        return result
