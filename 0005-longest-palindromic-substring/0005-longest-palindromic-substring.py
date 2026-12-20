class Solution:
    def longestPalindrome(self, s: str) -> str:
        def expand(left, right):
            nonlocal max_len, starting_point

            while (left>=0 and 
                    right<len(s) and 
                    s[left] == s[right]
            ):
                cur_len = right - left + 1
                
                if cur_len > max_len:
                    max_len = cur_len
                    starting_point = left
                    
                left-=1
                right+=1
        
        max_len = 0
        starting_point = 0

        for i in range(len(s)):
            # odd length palindrome check
            expand(i, i)

            # even length palindrome check
            expand(i, i+1)
        
        return s[starting_point: starting_point + max_len]