class Solution:
    def climbStairs(self, n: int) -> int:
        # To down approach n, n-1
        one_stairs_count = 1
        two_stairs_count = 2

        if n <=3:
            return n

        for i in range(3, n+1):
            total_count = one_stairs_count + two_stairs_count

            temp_two_stairs_count = two_stairs_count
            two_stairs_count = total_count
            one_stairs_count = temp_two_stairs_count
        
        return total_count

        # def fibonacci(n):
        #     # fibonacci
        #     if n <= 2:
        #         return n
            
        #     if n in lookup_d:
        #         return lookup_d[n]
            
        #     lookup_d[n] = fibonacci(n-1) + fibonacci(n-2)

        #     return lookup_d[n]
        
        # lookup_d = {}
        # return fibonacci(n)

s = Solution()
ans = s.climbStairs(135)
print(ans)