class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        dp = {}

        def solve(row, col):
            if row == len(triangle) - 1:
                return triangle[row][col]
            
            if (row, col) in dp:
                return dp[(row, col)]
            
            dp[(row, col)] = triangle[row][col] + min(solve(row+1, col), solve(row+1, col+1))

            return dp[(row, col)]
        
        return solve(0, 0)