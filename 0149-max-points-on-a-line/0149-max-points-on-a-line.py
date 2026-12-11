class Solution:
    def maxPoints(self, points: list[list[int]]) -> int:
        n = len(points)

        if n == 1:
            return 1
        
        result = 0

        for i in range(0, n):
            for j in range(i+1, n):
                dx = points[j][0] - points[i][0] # (x2-x1)
                dy = points[j][1] - points[i][1] # (y2-y1)

                count = 2

                # we can use dy/dx to get slope and compare with next points, but div is expensive
                # so we use multiplication
                # dy/dx == dy_/dx_ becomes this dy*dx_ == dy_*dx

                for k in range(0, n):
                    if k!=i and k!=j:
                        # find the third slope here
                        dx_ = points[k][0] - points[i][0] # (x3-x1)
                        dy_ = points[k][1] - points[i][1] # (y3-y1)
                        
                        if dy * dx_ == dy_ * dx:
                            count+=1
                
                result = max(result, count)
        return result