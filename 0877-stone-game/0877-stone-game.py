class Solution:
    def stoneGame(self, piles: list[int]) -> bool:
        # if its positive alice wins if its negative bob wins 

        dp = [[0 for _ in range(len(piles))] for _ in range(len(piles))]
        n = len(piles)
        for i in range(n):
            dp[i][i] = piles[i]
        
        for i in range(n - 1, -1, -1):
            for j in range(i + 1, n):
                # take first or last 
                take_left  = piles[i] - dp[i + 1][j]
                take_right = piles[j] - dp[i][j - 1]
                dp[i][j] = max(take_left, take_right)
        
        print(dp)
        if dp[0][n-1] > 0:
            return True
        else:
            return False