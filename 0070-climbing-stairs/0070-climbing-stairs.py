class Solution:
    def climbStairs(self, n: int) -> int:
        # To down approach n, n-1
        lookup_dict = {}

        def calculate_ways(n):
            if n <= 2:
                return n
            
            if n in lookup_dict:
                return lookup_dict[n]

            lookup_dict[n] = calculate_ways(n-1) + calculate_ways(n-2)
            
            return lookup_dict[n]

        return calculate_ways(n)