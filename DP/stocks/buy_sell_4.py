class Solution:
    """
    return max profit earned by buying and selling stocks atmost twice.
    """
    
    # space optimization
    def maxProfit(self, prices: list[int], k: int) -> int:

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

    
s = Solution()
prices = [3,5,0,4]
k = 2
print(s.maxProfit(prices, k))