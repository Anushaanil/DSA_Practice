class Solution:
    """
    return max profit earned by buying and selling a stock on any day atmost once.
    """
    def stockBuySell(self, arr, n):
        min_stock = arr[0]
        profit = 0

        for i in range(1, n):
            cost = arr[i] - min_stock
            profit = max(profit, cost)
            min_stock = min(min_stock, arr[i])

        return profit


arr = [10, 7, 5, 8, 11, 9]
s = Solution()
print(s.stockBuySell(arr, len(arr)))