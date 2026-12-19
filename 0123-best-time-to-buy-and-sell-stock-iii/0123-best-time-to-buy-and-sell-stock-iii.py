class Solution:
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