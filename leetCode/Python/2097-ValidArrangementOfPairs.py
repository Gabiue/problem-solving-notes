# 2097. Valid Arrangement of Pairs (Hard)
# https://leetcode.com/problems/valid-arrangement-of-pairs/
# Reorder the pairs so each pair's end equals the next pair's start,
# using every pair exactly once (an Eulerian path over the pairs as edges).

from collections import defaultdict

class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = defaultdict(list)
        balance = defaultdict(int)  # edges out - edges in
        for start, end in pairs:
            graph[start].append(end)
            balance[start] += 1
            balance[end] -= 1

        first = pairs[0][0]  # any node works if the path is a cycle
        for node, diff in balance.items():
            if diff == 1:  # one more edge out than in: the path must start here
                first = node
                break

        # Hierholzer: walk unused edges; a node is done when it has none left
        stack = [first]
        path = []
        while stack:
            node = stack[-1]
            if graph[node]:
                stack.append(graph[node].pop())
            else:
                path.append(stack.pop())

        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]
