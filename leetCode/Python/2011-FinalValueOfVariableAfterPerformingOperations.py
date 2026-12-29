# 2011. Final Value of Variable After Performing Operations (Easy)
# https://leetcode.com/problems/final-value-of-variable-after-performing-operations/
# X starts at 0; each operation is ++X, X++, --X or X--.
# Return the final value of X after performing all operations.

class Solution:
    def finalValueAfterOperations(self, operations: list[str]) -> int:
        # the middle char is the sign in all four forms
        return sum(1 if op[1] == '+' else -1 for op in operations)
