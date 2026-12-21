# 980. Unique Paths III (Hard)
# https://leetcode.com/problems/unique-paths-iii/
# Grid cells: 1 = start, 2 = end, 0 = empty, -1 = obstacle.
# Count the 4-directional walks from start to end that visit
# every non-obstacle cell exactly once.

class Solution:
    def uniquePathsIII(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        free = 0
        for r in range(m):
            for c in range(n):
                if grid[r][c] != -1:
                    free += 1
                if grid[r][c] == 1:
                    sr, sc = r, c

        # left = walkable cells not visited yet, counting (r, c) itself
        def dfs(r: int, c: int, left: int) -> int:
            if r < 0 or r >= m or c < 0 or c >= n or grid[r][c] == -1:
                return 0
            if grid[r][c] == 2:
                return 1 if left == 1 else 0  # the end must be the last cell
            saved = grid[r][c]
            grid[r][c] = -1  # mark as visited so the walk can't step here again
            paths = (dfs(r + 1, c, left - 1) + dfs(r - 1, c, left - 1)
                     + dfs(r, c + 1, left - 1) + dfs(r, c - 1, left - 1))
            grid[r][c] = saved  # undo the mark (backtrack)
            return paths

        return dfs(sr, sc, free)
