class Solution:
    def coinChangeTopDown(self, coins: list[int], amount: int) -> int:
        if amount == 0:
            return 0
        
        dp = {}

        def helper(cur_ind, remaining):
            # Always basecase must be evaluated first before memoization
            if remaining == 0:
                return 0
            
            elif remaining < 0 or cur_ind == len(coins):
                return float('inf')
            
            if (cur_ind, remaining) in dp:
                return dp[(cur_ind, remaining)]
            
            coin_take = 1  + helper(cur_ind, remaining - coins[cur_ind])
            coin_skip = helper(cur_ind+1, remaining)

            dp[(cur_ind, remaining)] = min(coin_take, coin_skip)
            return dp[(cur_ind, remaining)]
        
        
        min_coins = helper(0, amount)
        return min_coins if min_coins!=float('inf') else -1
    
    def coinChangeBottomUp(self, coins: list[int], amount: int) -> int:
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
        


s = Solution()
coins = [1,2,5]
amount = 11
print(s.coinChangeBottomUp(coins, amount))