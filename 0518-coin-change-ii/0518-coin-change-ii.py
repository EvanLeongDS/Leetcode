class Solution:
    def change(self, amount: int, coins: list[int]) -> int:

        
        n = len(coins)
        dp = [[0 for _ in range(amount + 1)] for _ in range(n)]  # dp[coin][amount]

        # base case for table
        for i in range(n):
            dp[i][0] = 1 # 0 ways to make 0 coins is 1 combination

        # build table 
        for c in range(n):
            for a in range(1, amount + 1):
                skip = dp[c-1][a]
                if coins[c] <= a:
                    use = dp[c][a - coins[c]]
                else:
                    use = 0
                dp[c][a] = skip + use # skip and take

        return dp[n-1][amount]