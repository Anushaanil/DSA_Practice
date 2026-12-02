from typing import List

# Definition for a QuadTree node.
class Node:
    def __init__(self, val, isLeaf, topLeft, topRight, bottomLeft, bottomRight):
        self.val = val
        self.isLeaf = isLeaf
        self.topLeft = topLeft
        self.topRight = topRight
        self.bottomLeft = bottomLeft
        self.bottomRight = bottomRight


class Solution:
    def construct(self, grid: List[List[int]]) -> 'Node':
        def is_all_same(grid, x, y, n):
            for i in range(x, n):
                for j in range(y, n):
                    if grid[x][y]!=grid[i][j]:
                        return False
            return True

        def solve(grid, x, y, n):
            if is_all_same(grid, x, y, n):
                return Node(grid[x][y], True, None, None, None, None)
            else:
                root = Node(1, False, None, None, None, None)
                root.topLeft = solve(grid, x, y, n//2)
                root.topRight = solve(grid, x, y+n//2, n//2)
                root.bottomLeft = solve(grid, x+n//2, y, n//2)
                root.bottomRight = solve(grid, x+n//2, y+n//2, n//2)

                return root

        return solve(grid, 0, 0, len(grid))


s = Solution()
grid = [[0, 1], [1, 0]]
root = s.construct(grid)
print(root)
s.printTree(root)