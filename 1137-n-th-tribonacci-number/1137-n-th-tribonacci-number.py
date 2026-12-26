class Solution:
    def tribonacci(self, n: int) -> int:
        # establish array 
        dp = [0 for _ in range(n + 1)]

        # address n=0 and n=1
        if n == 0:
            return 0 
        if n == 1:
            return 1
        # base cases 
        dp[0] = 0
        dp[1] = 1
        dp[2] = 1

        # build dp table 
        for i in range(3, n + 1):
            dp[i] = dp[i-3] + dp[i-2] + dp[i-1]
            
        return dp[n]