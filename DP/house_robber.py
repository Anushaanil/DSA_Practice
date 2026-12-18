class Solution:
    def robTopDown(self, nums: list[int]) -> int:
        d = {}

        def dfs(i):
            if i >= len(nums):
                return 0
            
            if i in d:
                return d[i]
            
            rob = nums[i] + dfs(i+2)
            skip = dfs(i+1)

            d[i] = max(rob, skip)
            return d[i]
            
        return dfs(0)
    
    def robNoRecursion(self, nums: list[int]) -> int:
        n = len(nums)
        
        if n==0:
            return 0
        
        dp = [0] * n
        # print(dp)

        for i in range(n-1, -1, -1):
            # rob the current house
            rob = nums[i] + (dp[i+2] if i+2 < n else 0)
            print(i+1, n)
            skip = dp[i+1] if i+1 < n else 0
            dp[i] = max(rob, skip)

            print(dp)

        return dp[0]

# Input:
# nums = [1, 2, 3, 1]

# Output: 4
# Explanation: Rob house 1 (money = 1) and then rob house 3 (money = 3).
# Total amount you can rob = 1 + 3 = 4.
        
# 2+9+5 = 16
# 7+3+5 = 15
# [2,7,9,3,1,5]
# Complexity:
# - Time: \(O(2^n)\) worst case.
# - Space: \(O(n)\) recursion stack.
    
s = Solution()
nums = [2,7,9,3,1,5]
print(s.robNoRecursion(nums))