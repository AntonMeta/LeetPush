class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        P = [0] * (n + 1)
        C = [0] * (n + 1)
        for j in range(n):
            P[j + 1] = P[j] + nums[j]
            C[j + 1] = C[j] + cost[j]

        INF = float('inf')
        dp = [INF] * (n + 1)
        dp[0] = 0

        for j in range(1, n + 1):
            for i in range(j):
                kawalek = P[j] * (C[j] - C[i])
                kara = k * (C[n] - C[i])
                dp[j] = min(dp[j], dp[i] + kawalek + kara)

        return dp[n]