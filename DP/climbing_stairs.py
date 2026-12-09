class Solution:
    def climbStairs(self, n: int) -> int:
        # count = 0
        # a_count = n
        # b_count = n

        # while a_count>0:
        #     one_rem = n - 1
        #     count+=one_rem
        #     a_count-=1
        
        
        # while b_count>0:
        #     two_rem = n - 2
        #     count+=two_rem

        #     b_count-=2
        
        # return count

        def fibonacci(n):
            # fibonacci
            if n <= 2:
                return n
            
            if n in lookup_d:
                return lookup_d[n]
            
            lookup_d[n] = fibonacci(n-1) + fibonacci(n-2)

            return lookup_d[n]
        
        lookup_d = {}
        return fibonacci(n)

s = Solution()
ans = s.climbStairs(135)
print(ans)