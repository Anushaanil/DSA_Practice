class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        board = [['.' for _ in range(n)] for _ in range(n)]
        res = []
        
        def is_valid_position(row, col):
            # check upwards
            for i in range(row-1, -1, -1):
                if board[i][col] == 'Q':
                    return False

            # check diagonal
            i, j = row-1, col+1
            while i>=0 and j<n:
                if board[i][j] == 'Q':
                    return False
                i-=1
                j+=1

            # check anti diagonal
            i, j = row-1, col-1
            while i>=0 and j>=0:
                if board[i][j] == 'Q':
                    return False
                i-=1
                j-=1

            return True

        def solve(board, row):
            if row >= n:
                res.append([''.join(row) for row in board])
                return
            
            for col in range(n):
                if is_valid_position(row, col):
                    board[row][col] = 'Q'
                    solve(board, row+1)
                    board[row][col] = '.'

        solve(board, 0)
        
        return res