class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        # greedy sum doesn't guarantee min path sum
        # min_path = triangle[0][0]
        # min_prev_index = 0
        
        # for i in range(1, len(triangle)):
        #     min_val = float('inf')

        #     for j in range(min_prev_index, min_prev_index+2):
        #         if triangle[i][j] < min_val:
        #             min_val = triangle[i][j]
        #             min_index = j

        #     min_path += min_val
        #     min_prev_index = min_index
        
        # return min_path

        pass
    
    
    # approach 1 - recursion + memo O(n2)
    def minimumTotalRecursion(self, triangle: list[list[int]]) -> int:
        dp = {}

        def solve(row, col):
            if row == len(triangle) - 1:
                return triangle[row][col]
            
            if (row, col) in dp:
                return dp[(row, col)]
            
            dp[(row, col)] = triangle[row][col] + min(solve(row+1, col), solve(row+1, col+1))

            return dp[(row, col)]
        
        return solve(0, 0)
    
    # approach 2 - bottom up with 2d array O(n2)
    def minimumTotalBottomUpDP(self, triangle: list[list[int]]) -> int:
        dp = triangle.copy()

        for row in range(len(triangle)-2, -1, -1):
            for col in range(len(triangle[row])):
                dp[row][col] = dp[row][col] + min(dp[row+1][col], dp[row+1][col+1])
        
        print(dp)
        return dp[0][0]
    
    # approach 3 - bottom up with 1d array O(n2)
    def minimumTotalBottomUpDP(self, triangle: list[list[int]]) -> int:
        # only store the required values
        dp = triangle[len(triangle) - 1]

        for row in range(len(triangle)-2, -1, -1):
            for col in range(len(triangle[row])):
                dp[col] = triangle[row][col] + min(dp[col], dp[col+1])
        
        return dp[0]
    
    # approach 4 - modify i/p and find the running sum
    def minimumTotalSum(self, triangle: list[list[int]]) -> int:
        row_size = len(triangle)

        for row in range(1, row_size):
            for col in range(len(triangle[row])):
                triangle[row][col] += min(
                                        (triangle[row-1][max(col-1, 0)]), 
                                        (triangle[row-1][min(col, len(triangle[row-1])-1)])
                                    )
        return min(triangle[row_size-1])

    


s = Solution()
triangle = [[2], [3, 4], [6, 5, 1]]
# triangle = [[-1], [2,3], [1,-1,-3]]
print(s.minimumTotalSum(triangle))