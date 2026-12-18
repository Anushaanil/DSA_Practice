class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        row_size = len(grid)
        col_size = len(grid[0])
        dp = {}

        def solve(row, col):
            if row == row_size - 1 and col == col_size -1:
                dp[(row, col)] = grid[row][col]
                return dp[(row, col)]
            
            if (row, col) in dp:
                return dp[(row, col)]
            
            # last row can only go right
            if row == row_size - 1:
                dp[(row, col)] = grid[row][col] + solve(row, col+1)
                return dp[(row, col)]
            
            # can only go down
            elif col == col_size -1:
                dp[(row, col)] = grid[row][col] + solve(row+1, col)
                return dp[(row, col)]
            
            else:
                dp[(row, col)] = grid[row][col] + min(solve(row+1, col), solve(row, col+1))
                return dp[(row, col)]
        
        return solve(0, 0)