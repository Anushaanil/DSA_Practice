class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        row_size = len(obstacleGrid)
        col_size = len(obstacleGrid[0])

        dp_grid = [[0]*col_size for _ in range(row_size)]

        for row in range(row_size):
            for col in range(col_size):
                if obstacleGrid[row][col] == 1:
                    dp_grid[row][col] = 0
                
                elif row == 0 and col == 0:
                    dp_grid[row][col] = 1

                elif row == 0:
                    dp_grid[row][col]+= dp_grid[row][col-1]
                
                elif col == 0:
                    dp_grid[row][col]+= dp_grid[row-1][col]

                else:
                    dp_grid[row][col]+= dp_grid[row-1][col] + dp_grid[row][col-1] # top and left

        return dp_grid[row_size-1][col_size-1]