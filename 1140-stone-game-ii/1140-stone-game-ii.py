class Solution:
    def stoneGameII(self, piles: list[int]) -> int:
        n = len(piles)
        dp = [[0 for _ in range(n + 1)] for _ in range(n + 1)]

        # base case 
        for i in range(n + 1):
            dp[n-1][i] = piles[n-1]

        # total stones from pile i to the end
        left = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            left[i] = left[i + 1] + piles[i]

        # find the total sum
        # build the dp table 
        # the choice is between taking 1 up to 2m piles
        for i in range(n, -1, -1):
            for M in range(1, n):
                best = 0
                for X in range(1, 2 * M + 1):
                    if i + X > n:
                        break
                    opp = dp[i + X][max(M, X)]# how does the oppoennt play
                    best = max(best, left[i]- opp)
                dp[i][M] = best
        print(dp)
        return dp[0][1]