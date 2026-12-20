class Solution:
    """
    return max profit earned by buying and selling stocks multiple times.
    """
    def stockBuySell2(self, arr, n):
        dp = {}

        def solve(ind, buy):
            if ind == n: 
                return 0

            if (ind, buy) in dp:
                return dp[(ind, buy)] 
            
            profit = 0

            if buy:
                profit = max(
                    -arr[ind] + solve(ind+1, 0), # subtract val from profit as we buy
                    0 + solve(ind+1, 1) # no val as we did not choose to buy
                )

            # sell
            else:
                profit  = max(
                    arr[ind] + solve(ind+1, 1), # as well sell, add on to profit
                    0 + solve(ind+1, 0) # no sell
                )

            dp[(ind, buy)] = profit
            return dp[(ind, buy)]

        return solve(0, 1)

arr = [7,1,5,3,6,4]
s = Solution()
print(s.stockBuySell2(arr, len(arr)))