class Solution:
    def solveNQueensApproach1(self, n: int) -> list[list[str]]:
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

            # can be placed here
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

    def solveNQueens(self, n: int) -> list[list[str]]:
        board = [['.' for _ in range(n)] for _ in range(n)]
        res = []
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
            if row >= n:
                res.append([''.join(row) for row in board])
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

        return res

    def totalNQueensApproach1(self, n: int) -> int:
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

    def totalNQueens(self, n: int) -> int:
        count = 0
        cols, diagonals, antidiagonals = set(), set(), set()

        def solve(row):
            nonlocal count

            if row >= n:
                count+=1
                return
            
            for col in range(n):
                if col in cols:
                    continue
                elif (row+col) in diagonals:
                    continue
                elif (row-col) in antidiagonals:
                    continue

                cols.add(col)
                diagonals.add(row+col)
                antidiagonals.add(row-col)

                solve(row+1)

                cols.remove(col)
                diagonals.remove(row+col)
                antidiagonals.remove(row-col)

        solve(0)
        return count
    
s = Solution()
ans = s.solveNQueens(5)
print(len(ans))

p = s.totalNQueens(5)
print(p)

print(len(ans) == p)
