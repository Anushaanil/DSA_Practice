class Solution:
    def maxPoints(self, points: list[list[int]]) -> int:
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

                dx, dy = dx // theta, dy // theta

                if dx < 0 or (dx == 0 and dy < 0):
                    dx = -dx
                    dy = -dy

                key = (dx, dy)

                slope_count[key] = slope_count.get(key, 0) + 1

            current_max_count = max(slope_count.values(), default=0)
            result = max(
                result, 
                duplicate_count + current_max_count + 1
            )

        return result