class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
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
        
        return grid[row_size-1][col_size-1]