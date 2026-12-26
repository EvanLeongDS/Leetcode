class Solution:
    def integerBreak(self, n: int) -> int:
        dp = [0 for _ in range(n+1)]
        dp[0] = 0
        dp[1]  = 0

        for i in range(2, n+1):
            for j in range(1, i):
                dp[i] = max(j * dp[i - j], j * (i-j), dp[i])

        return dp[n]