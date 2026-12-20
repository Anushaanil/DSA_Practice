class Solution:
    def maximalSquare(self, matrix: list[list[str]]) -> int:
        row_size = len(matrix)
        col_size = len(matrix[0])
        max_ones = 0

        for row in range(row_size):
            for col in range(col_size):
                if matrix[row][col] == "0":
                    matrix[row][col] = 0
                    continue

                elif row == 0 or col == 0:
                    matrix[row][col]= int(matrix[row][col])

                else:
                    matrix[row][col]= int(matrix[row][col]) + min(
                        # check all 3 squares
                        int(matrix[row-1][col-1]),
                        int(matrix[row-1][col]),
                        int(matrix[row][col-1]),
                    )

                max_ones = max(max_ones, matrix[row][col])
       
        return max_ones * max_ones

s  = Solution()
matrix = matrix = [["1", "0", "1", "0", "0"], ["1", "0", "1", "1", "1"], ["1", "1", "1", "1", "1"], ["1", "0", "1", "1", "1"]]
print(s.maximalSquare(matrix))