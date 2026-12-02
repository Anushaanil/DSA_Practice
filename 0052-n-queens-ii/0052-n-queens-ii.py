class Solution:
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