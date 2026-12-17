class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        # Bottom up
        length_list = [1] * len(nums)

        for i in range(len(nums)):
            for j in range(0, i):
                if nums[j] < nums[i]:
                    length_list[i] = max(length_list[i], 1 + length_list[j])
        
        return max(length_list)