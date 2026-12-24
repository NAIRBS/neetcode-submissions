class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        ROWS, COLS = len(matrix), len(matrix[0]) # Grid dimensions for bounds checking
        dp = {} # Memoization cache mapping (row, col) -> longest increasing path length starting there
        def dfs(r: int, c: int, prevVal: int) -> int:
            if ( # Base case: out of bounds or not strictly increasing from previous cell
                r < 0
                or r == ROWS
                or c < 0
                or c == COLS
                or matrix[r][c] <= prevVal
            ):
                return 0
            # Return cached result if this cell's longest path has already been computed
            if (r, c) in dp:
                return dp[(r, c)]
            # At minimum, the path includes the current cell itself
            res = 1
            # Explore all 4 cardinal directions and extend the best valid path
            res = max(res, 1 + dfs(r + 1, c, matrix[r][c]))  # Down
            res = max(res, 1 + dfs(r - 1, c, matrix[r][c]))  # Up
            res = max(res, 1 + dfs(r, c + 1, matrix[r][c]))  # Right
            res = max(res, 1 + dfs(r, c - 1, matrix[r][c]))  # Left
            # Store and return the longest increasing path starting at (r, c)
            dp[(r, c)] = res
            return res
        # Run DFS from every cell (prevVal = -1 assumes non-negative matrix values)
        for r in range(ROWS):
            for c in range(COLS):
                dfs(r, c, -1)
        # Longest path across the entire matrix is the max value in dp
        return max(dp.values())