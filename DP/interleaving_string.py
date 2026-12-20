class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        s1_len = len(s1)
        s2_len = len(s2)
        s3_len = len(s3)

        if (s1_len + s2_len)!=s3_len:
            return False

        dp = {}

        def solve(i, j):

            if i==s1_len and j==s2_len and (i+j)==s3_len:
                return True
            
            if (i+j)>=s3_len:
                return False
            
            if (i,j) in dp:
                return dp[(i,j)]
            
            result = False
            if i < s1_len and s1[i] == s3[i+j]:
                result = solve(i+1, j)
            
            if result:
                dp[(i,j)] = result
                return dp[(i,j)]
            
            if j < s2_len and s2[j] == s3[i+j]:
                result = solve(i, j+1)
            
            dp[(i,j)] = result
            return dp[(i,j)]

        return solve(0, 0)


s1 = "aabcc"
s2 = "dbbca"
s3 = "aadbbbaccc"

s = Solution()
print(s.isInterleave(s1, s2, s3))