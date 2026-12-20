class Solution:
    """
    return max profit earned by buying and selling stocks atmost twice.
    """
    # This solution is great but is not space efficient
    def maxProfit(self, prices: list[int]) -> int:
        dp = {}

        def solve(ind, buy, cap):
            if cap == 0:
                return 0

            if ind == len(prices): 
                return 0

            if (ind, buy, cap) in dp:
                return dp[(ind, buy, cap)] 
            
            profit = 0

            if buy:
                profit = max(
                    -prices[ind] + solve(ind+1, 0, cap), # subtract val from profit as we buy
                    0 + solve(ind+1, 1, cap) # no val as we did not choose to buy
                )

            # sell
            else:
                profit  = max(
                    prices[ind] + solve(ind+1, 1, cap-1), # as well sell, add on to profit
                    0 + solve(ind+1, 0, cap) # no sell
                )

            dp[(ind, buy, cap)] = profit
            return dp[(ind, buy, cap)]

        return solve(0, 1, 2)
    
    # tabulation
    def maxProfitTabulation(self, prices: list[int]) -> int:
        dp = [[[0] * 3 for _ in range(2)] for _ in range(len(prices)+1)]

        print(dp, len(dp))

        for ind in range(len(prices) - 1, -1, -1):
            for buy in range(2):
                for cap in range(1, 3):
                    if buy:
                        dp[ind][buy][cap] = max(
                            -prices[ind] + dp[ind+1][0][cap],
                            dp[ind+1][1][cap]
                        )

                    else:
                        dp[ind][buy][cap] = max(
                            prices[ind] + dp[ind+1][1][cap - 1],
                            dp[ind+1][0][cap]
                        )

        return dp[0][1][2]
    
    # space optimization
    def maxProfitSpaceOptimal(self, prices: list[int]) -> int:
        next_dp = [[0] * 3 for _ in range(2)]

        for ind in range(len(prices) - 1, -1, -1):
            cur_dp = [[0] * 3 for _ in range(2)]

            for buy in range(2):
                for cap in range(1, 3):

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

        return next_dp[1][2]

    # 4 variables
    def maxProfitSpaceOptimal2(self, prices: list[int]) -> int:
        buy1 = buy2 = float('-inf')
        sell1 = sell2 = 0
        
        for price in prices:
            buy1 = max(buy1, -price)
            sell1 = max(sell1, buy1 + price)
            buy2 = max(buy2, sell1 - price)
            sell2 = max(sell2, buy2 + price)

        return sell2
    
s = Solution()
prices = [3,5,0,4]
print(s.maxProfitSpaceOptimal2(prices))