class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        row_size = len(triangle)

        for row in range(1, row_size):
            for col in range(len(triangle[row])):
                triangle[row][col] += min(
                                        (triangle[row-1][max(col-1, 0)]), 
                                        (triangle[row-1][min(col, len(triangle[row-1])-1)])
                                    )
        return min(triangle[row_size-1])