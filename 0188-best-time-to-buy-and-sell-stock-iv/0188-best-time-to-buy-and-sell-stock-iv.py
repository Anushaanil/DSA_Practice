class Solution:
    def maxProfit(self, k: int, prices: list[int]) -> int:
        next_dp = [[0] * (k+1) for _ in range(2)]

        for ind in range(len(prices) - 1, -1, -1):
            cur_dp = [[0] * (k+1) for _ in range(2)]

            for buy in range(2):
                for cap in range(1, k+1):

                    if buy:
                        cur_dp[buy][cap] = max(
                            -prices[ind] + next_dp[0][cap],
                            next_dp[1][cap]
                        )

                    else:
                        cur_dp[buy][cap] = max(
                            prices[ind] + next_dp[1][cap - 1],
                            next_dp[0][cap]
                        )

            next_dp = cur_dp

        return next_dp[1][k]