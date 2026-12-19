class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        row_size = len(obstacleGrid)
        col_size = len(obstacleGrid[0])
        
        def solve(row, col):
            if (row < 0 or row >= row_size or 
                col < 0 or col >= col_size or obstacleGrid[row][col] == 1):
                return 0
            
            if row == row_size - 1 and col == col_size - 1:
                return 1
            
            # move to right
            right = solve(row, col+1)
            down = solve(row+1, col)

            return right + down
        
        return solve(0, 0)
       
    def uniquePathsWithObstaclesBottomUp(self, obstacleGrid: list[list[int]]) -> int:
        row_size = len(obstacleGrid)
        col_size = len(obstacleGrid[0])

        dp_grid = [[0]*col_size for _ in range(row_size)]

        print(dp_grid)

        for row in range(row_size):
            for col in range(col_size):
                # always check for obstacle first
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

        print(dp_grid)
        return dp_grid[row_size-1][col_size-1]

obstacleGrid = [[1]]
s = Solution()
ans = s.uniquePathsWithObstaclesBottomUp(obstacleGrid)
print(ans)