# 1791. Find Center of Star Graph (Easy)
# https://leetcode.com/problems/find-center-of-star-graph/
# In a star graph one center node is connected to every other node.
# Given its edges, return the center.

class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        # every edge contains the center, so it's the node shared by any two edges
        u, v = edges[0]
        if u in edges[1]:
            return u
        return v
