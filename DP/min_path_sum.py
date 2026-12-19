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
                print('here', dp)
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
        
        print(dp)
        return solve(0, 0)

    def minPathSumBottomUp(self, grid: list[list[int]]) -> int:
        row_size = len(grid)
        col_size = len(grid[0])

        # fill the 1st row as no other way than left
        for col in range(1, col_size):
            grid[0][col]+= grid[0][col-1]

        # fill the 1st col as no other way than up
        for row in range(1, row_size):
            grid[row][0]+=grid[row-1][0]
        
        for row in range(1, row_size):
            for col in range(1, col_size):
                grid[row][col] += min(grid[row-1][col], grid[row][col-1])
        
        print(grid)
        return grid[row_size-1][col_size-1]
    
    def minPathSumBottomUpSimplified(self, grid: list[list[int]]) -> int:
        row_size = len(grid)
        col_size = len(grid[0])

        for row in range(row_size):
            for col in range(col_size):
                if row == 0 and col == 0:
                    continue

                elif row == 0:
                    grid[row][col]+= grid[row][col-1]
                
                elif col == 0:
                    grid[row][col]+=grid[row-1][col]

                else:
                    grid[row][col] += min(grid[row-1][col], grid[row][col-1])
        
        print(grid)
        return grid[row_size-1][col_size-1]
    
s = Solution()
grid = [[1, 3, 1], [1, 5, 1], [4, 2, 1]]
print(s.minPathSumBottomUpSimplified(grid))