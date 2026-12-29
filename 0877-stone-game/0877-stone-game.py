class Solution:
    def stoneGame(self, piles: list[int]) -> bool:
        # if its positive alice wins if its negative bob wins 
        # have the top right corner be the full piles and have all the others build up to it 
        n = len(piles)
        dp = [[0 for _ in range(n)] for _ in range(n)]

        # base case: if there is one stone just take it 
        for i in range(n):
            dp[i][i] = piles[i]
        
        # build the dp table all the way up to the top right 
        for i in range(n, -1, -1):
            for j in range(i + 1, n):
                take_left = piles[i] - dp[i+1][j]
                take_right = piles[j] - dp[i][j-1] 
                dp[i][j] = max(take_left, take_right)
        
        print(dp)
        if dp[0][n-1] > 0:
            return True
        else:
            return False