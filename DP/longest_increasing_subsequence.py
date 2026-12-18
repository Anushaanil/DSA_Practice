from bisect import bisect_left

class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        # Bottom up
        length_list = [1] * len(nums)

        for i in range(len(nums)):
            for j in range(0, i):
                if nums[j] < nums[i]:
                    length_list[i] = max(length_list[i], 1 + length_list[j])
        
        return max(length_list)
    

    # Patience Sorting technique.
    def lengthOfLISOptimal(self, nums: list[int]) -> int:
        valid_subsequence = []

        for num in nums:
            if not valid_subsequence or num > valid_subsequence[-1]:
                valid_subsequence.append(num)
            
            else:
                # finds 1st no. greater than num in array, built in binary search fn
                # idx = bisect_left(valid_subsequence, num)
                left = 0
                right = len(valid_subsequence) - 1

                while left <= right:
                    mid = (left + right)//2
                    if valid_subsequence[mid] < num:
                        left = mid + 1
                    else:
                        right = mid - 1

                """
                When the loop terminates:
                - Everything before left is smaller than num.
                - Everything from left onward is greater than or equal to num.
                Therefore, left is exactly the position where we need to replace an element.
                valid_subsequence - It stores the smallest possible ending value for an increasing subsequence of each length.
                """
                valid_subsequence[left] = num

        print(valid_subsequence)

        return len(valid_subsequence)


nums = [1,3,6,7,9,4,10,5,6]
s = Solution()
print(s.lengthOfLIS(nums))
print(s.lengthOfLISOptimal(nums))