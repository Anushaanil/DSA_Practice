class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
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