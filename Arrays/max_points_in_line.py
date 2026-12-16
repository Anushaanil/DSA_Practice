from math import gcd

class Solution:
    def maxPointsBF(self, points: list[list[int]]) -> int:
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

    def maxPointsOptimal(self, points: list[list[int]]) -> int:
        n = len(points)
        result = 0

        if n == 1:
            return 1
        
        for i in range(0, n):
            slope_count = {}
            duplicate_count = 0

            for j in range(0, n):
                if i==j: continue
                
                dx = points[j][0] - points[i][0]
                dy = points[j][1] - points[i][1]

                if dx == 0 and dy == 0:
                    duplicate_count += 1
                    continue

                theta = gcd(abs(dx), abs(dy))

                dx //= theta
                dy //= theta

                if dx < 0:
                    dx = -dx
                    dy = -dy

                key = (dx, dy)

                slope_count[key] = slope_count.get(key, 0) + 1

            current_max_count = max(slope_count.values(), default=0)
            result = max(result, duplicate_count + current_max_count + 1)

        return result


        
s = Solution()
points = [[1, 1], [3, 2], [5, 3], [4, 1], [2, 3], [1, 4]]
ans = s.maxPointsOptimal(points)
print(ans)