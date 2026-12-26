import math
class Solution:
    def numSquares(self, n: int) -> int:
        if n == 1:
            return 1 

        # get a list of perfect squares
        square_list = []
        s = 1
        while s ** 2 <= n:
            square_list.append(s ** 2)
            s += 1 
        
        # build the dp table 
        dp = [math.inf for _ in range(n + 1)]
        dp[0] = 0 

        for i in range(1, n+1):
            for square in square_list:
                if square <= i:
                    dp[i] = min(1 + dp[i - square], dp[i])
        print(dp)
        return dp[n]