class Solution:
    def totalNQueens(self, n: int) -> int:
        board = [['.' for _ in range(n)] for _ in range(n)]
        count = 0
        cols, diagonals, antidiagonals = set(), set(), set()

        def is_valid_position(row, col):
            # check upwards
            if col in cols:
                return False

            # check anti diagonal
            if row-col in antidiagonals:
                return False
            
            # check diagonal
            if row+col in diagonals:
                return False
            
            # can be placed here
            return True

        def solve(board, row):
            nonlocal count
            if row >= n:
                count+=1
                return
                
            for col in range(n):
                if is_valid_position(row, col):
                    board[row][col] = 'Q'
                    cols.add(col)
                    diagonals.add(row+col)
                    antidiagonals.add(row-col)

                    solve(board, row+1)

                    board[row][col] = '.'
                    cols.remove(col)
                    diagonals.remove(row+col)
                    antidiagonals.remove(row-col)

        solve(board, 0)

        return count