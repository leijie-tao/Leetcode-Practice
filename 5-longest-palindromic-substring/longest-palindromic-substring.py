class Solution:
    def longestPalindrome(self, s: str) -> str:
        m = len(s)
        if m == 0:
            return ""
        
        # dp: if substring s[i:j] is a palindrom
        dp = [[False] * m for _ in range(m)]
        start, max_len = 0, 1

        for i in range(m - 1, -1, -1):
            for j in range(i, m):
                if s[i] == s[j]:
                    # length <=2 or removing head & tail
                    if j - i <= 2 or dp[i + 1][j - 1]:
                        dp[i][j] = True
                        # if substring has larger length, update max_len
                        if j - i + 1 > max_len:
                            max_len = j - i + 1
                            start = i

        return s[start:start + max_len]

