# 52. N-Queens II (Hard)
# https://leetcode.com/problems/n-queens-ii/
# Place n queens on an n x n chessboard so that no two attack each other
# (same row, column or diagonal). Return the number of distinct solutions.

class Solution:
    def totalNQueens(self, n: int) -> int:
        cols, diags, anti = set(), set(), set()  # attacked columns and diagonals

        def place(r: int) -> int:  # ways to fill rows r..n-1, one queen per row
            if r == n:
                return 1
            count = 0
            for c in range(n):
                # cells on the same "\" diagonal share r - c; on the same "/" one, r + c
                if c in cols or r - c in diags or r + c in anti:
                    continue
                cols.add(c); diags.add(r - c); anti.add(r + c)
                count += place(r + 1)
                cols.remove(c); diags.remove(r - c); anti.remove(r + c)  # backtrack
            return count

        return place(0)
