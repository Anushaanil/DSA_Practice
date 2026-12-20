class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m = len(word1)
        n = len(word2)

        dp = {}

        # indices pointing movements from w1 and w2
        def solve(i, j):
            # base cases
            if j >= n: # w2 getting out of bound so return no.of deletions
                return m - i # deletions
            
            if i >= m:
                return n - j # insertions
            
            if (i,j) in dp:
                return dp[(i,j)]
            
            # characters match
            if word1[i] == word2[j]:
                dp[(i,j)] = solve(i+1, j+1) # move ahead
            
            else:
                insert = 1 + solve(i, j+1) # as we match and insert the char only j moves
                delete =  1 + solve(i+1, j)
                replace = 1 + solve(i+1, j+1)

                dp[(i,j)] = min(insert, delete, replace)
                
            return dp[(i,j)]
        
        return solve(0, 0)

s = Solution()
word1 = "intention"
word2 = "execution"
print(s.minDistance(word1, word2))