class Solution:
    def maximalSquare(self, matrix: list[list[str]]) -> int:
        # Initialize a dp table: max side of current square vertices
        m = len(matrix)
        n = len(matrix[0])
        dp = [[0] * (n + 1) for _ in range(m + 1)]  #(n+1)*(m+1) deals with i-1 and j-1
        max_side = 0

        for i in range(1, m + 1):
            for j in range(1, n + 1):
                # Iterate with index of dp. (extra paddings)
                # dp[i][j] is related to matrix[i-1][j-1]
                if matrix[i - 1][j - 1] == '1':
                    dp[i][j] = min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1]) + 1
                    max_side = max(max_side, dp[i][j])

        # Return the square(side * side)          
        return max_side * max_side

