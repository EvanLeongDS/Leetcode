class Solution:
    def lastStoneWeightII(self, stones: list[int]) -> int:
        total = sum(stones)
        half = total // 2 

        dp = [[False for _ in range(half + 1)] for _ in range(len(stones) + 1)]
        dp[0][0] = True # You can get a sum of 0 with 0 stones

        for i in range(half + 1):
            for j in range(1, len(stones) + 1):
                stone = stones[j-1]
                skip = dp[j-1][i]
                take = stone <= i and dp[j - 1][i - stone]
                dp[j][i] = skip or take
        
        for i in range(half, -1, -1):             # biggest reachable sum ≤ half
            if dp[len(stones)][i]:
                return total - 2 * i