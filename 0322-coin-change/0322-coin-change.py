class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        if amount == 0:
            return 0
        
        min_coins = [float('inf')] * (amount+1)
        min_coins[0] = 0 # to make amount 0 we don't need any coins

        # iterate over each amount that makes up to amount
        for i in range(1, amount+1):
            # iterate over the coins we have
            for coin in coins:
                if i >= coin:
                    min_coins[i] = min(min_coins[i], 1 + min_coins[i - coin])
        
        min_coins_required = min_coins[-1] if min_coins[-1]!=float('inf') else -1
        return min_coins_required