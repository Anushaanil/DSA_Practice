class Solution:
    def longestPalindrome(self, s: str) -> str:
        ### This solution gives TLE on memory as it stores results for every substring produced.
        def is_palindrome(i, j):
            if i>=j:
                return True
            
            if (i, j) in dp:
                return dp[(i,j)]
            
            if s[i] == s[j]:
                dp[(i, j)] = is_palindrome(i+1, j-1)
                return dp[(i, j)]
            
            return False
            
        dp = {}
        max_len = 0
        starting_point = 0

        for i in range(len(s)):
            for j in range(i, len(s)):
                if is_palindrome(i, j):
                    if j-i+1 > max_len:
                        max_len = j-i+1
                        starting_point = i
        
        return s[starting_point:starting_point+max_len]
    
    
class Solution:
    def longestPalindrome(self, s: str) -> str:
        # Expand around center, Just two pointers expanding outwards.
        # this is not dp as it doesn't involve any memoization or solving sub problems.

        max_len = 0
        starting_point = 0

        def expand(left, right):
            nonlocal max_len, starting_point

            while (left >= 0 and
                   right < len(s) and
                   s[left] == s[right]):

                current_len = right - left + 1

                if current_len > max_len:
                    max_len = current_len
                    starting_point = left

                left -= 1
                right += 1

        for i in range(len(s)):

            # Odd-length palindrome: one center character
            expand(i, i)

            # Even-length palindrome: center between two characters
            expand(i, i + 1)

        return s[starting_point:starting_point + max_len]


sol = Solution()
s = "babad"
print(sol.longestPalindrome(s))

            


sol = Solution()
s = "babad"
print(sol.longestPalindrome(s))