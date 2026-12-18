class Solution:
    def rob(self, nums: list[int]) -> int:
        n = len(nums)

        if n == 0:
            return 0

        dp = [0] * n

        for i in range(n-1, -1, -1):
            rob = nums[i] + (dp[i+2] if i+2 < n else 0)
            skip =  dp[i+1] if i+1 < n else 0

            dp[i] = max(rob, skip)
        
        return dp[0]