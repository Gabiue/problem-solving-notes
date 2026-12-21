# 1028. Recover a Tree From Preorder Traversal (Hard)
# https://leetcode.com/problems/recover-a-tree-from-preorder-traversal/
# A preorder DFS wrote each node as D dashes (its depth) followed by its value.
# If a node has only one child, it is the left child.
# Given that traversal string, rebuild the tree and return its root.

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def recoverFromPreorder(self, traversal: str) -> TreeNode | None:
        stack = []  # path from the root to the last node read; stack[d] is at depth d
        i = 0
        while i < len(traversal):
            depth = 0
            while traversal[i] == "-":
                depth += 1
                i += 1
            val = 0
            while i < len(traversal) and traversal[i].isdigit():
                val = val * 10 + int(traversal[i])
                i += 1

            node = TreeNode(val)
            del stack[depth:]  # go back up until the parent (depth - 1) is on top
            if stack:
                parent = stack[-1]
                if parent.left is None:
                    parent.left = node
                else:
                    parent.right = node
            stack.append(node)
        return stack[0]
