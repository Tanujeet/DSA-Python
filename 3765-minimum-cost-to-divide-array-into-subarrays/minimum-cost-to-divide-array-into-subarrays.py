class Solution:
    def minimumCost(self, nums: list[int], cost: list[int], k: int) -> int:
        n = len(nums)
        pn = [0] * (n + 1)
        pc = [0] * (n + 1)
        for idx in range(n):
            pn[idx + 1] = pn[idx] + nums[idx]
            pc[idx + 1] = pc[idx] + cost[idx]

        dp = [float('inf')] * (n + 1)
        dp[0] = 0
        for j in range(1, n + 1):
            for i in range(j):
                dp[j] = min(dp[j], dp[i] + pn[j] * (pc[j] - pc[i]) + k * (pc[n] - pc[i]))
        return dp[n]