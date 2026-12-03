class Solution:
    # # top-down: recursively search for the target, and use memo to avoid recomputing
    # def uniquePaths(self, m: int, n: int) -> int:
    #     memo = [[-1] * n for _ in range(m)]
    #     def helper(i, j):
    #         # stop condition
    #         if i >= m or j >= n:
    #             return 0
    #         if i == m - 1 and j == n - 1:
    #             return 1
    #         if memo[i][j] != -1:
    #             return memo[i][j]
    #         # compute the value of an unvisited memo
    #         memo[i][j] = helper(i + 1, j) + helper(i, j + 1)
    #         return memo[i][j]

    #     return helper(0, 0)



    # Bottom-up: update from the smallest base cases up to the target
    def uniquePaths(self, m: int, n: int) -> int:
        # initialize dp[i][j]: the total number of unique paths from (0, 0) to (i, j)
        dp = [[None] * n for _ in range(m)] 
        # base case
        for i in range(m):
            dp[i][0] = 1
        for j in range(n):
            dp[0][j] = 1
        # bottom-up
        for i in range(1, m):
            for j in range(1, n):
                dp[i][j] = dp[i-1][j] + dp[i][j-1]

        return dp[m-1][n-1]
