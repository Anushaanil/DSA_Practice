class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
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
                
                valid_subsequence[left] = num

        return len(valid_subsequence)