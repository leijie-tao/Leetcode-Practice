class Solution:
    # Bottom-up
    def minPathSum(self, grid: list[list[int]]) -> int:
        # Initialize a 2D dp table
        m = len(grid)
        n = len(grid[0])
        dp = [[float('inf')] * n for _ in range(m)]
        
        # Base case: start & boundary
        min_edge_sum_x = 0
        for x in range(m):
            min_edge_sum_x += grid[x][0]
            dp[x][0] = min_edge_sum_x
        min_edge_sum_y = 0
        for y in range(n):
            min_edge_sum_y += grid[0][y]
            dp[0][y] = min_edge_sum_y
        
        # Iteration each cell and update dp table, using previous value
        for i in range(1, m):
            for j in range(1, n):
                dp[i][j] = min(dp[i-1][j]+grid[i][j], dp[i][j-1]+grid[i][j])

        return dp[m - 1][n - 1]
