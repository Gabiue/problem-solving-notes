# 3530. Maximum Profit from Valid Topological Order in DAG (Hard)
# https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag/
# Process the nodes of a DAG in a valid topological order; the node at
# 1-based position p earns score[node] * p.
# Return the maximum total profit over all valid orders.

class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        pre = [0] * n  # pre[v]: bitmask of the nodes that must come before v
        for u, v in edges:
            pre[v] |= 1 << u

        full = 1 << n
        dp = [-1] * full  # dp[mask]: best profit after processing exactly the nodes in mask
        dp[0] = 0
        for mask in range(full):
            cur = dp[mask]
            if cur < 0:  # this set of nodes can't be done first (breaks some edge)
                continue
            pos = mask.bit_count() + 1  # the next node always takes this position
            free = (full - 1) & ~mask
            while free:
                low = free & -free  # lowest unprocessed node, as a single bit
                free ^= low
                v = low.bit_length() - 1
                if pre[v] & mask == pre[v]:  # all of v's prerequisites are done
                    nxt = mask | low
                    val = cur + score[v] * pos
                    if val > dp[nxt]:
                        dp[nxt] = val
        return dp[full - 1]
