import heapq

class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: list[int], capital: list[int]) -> int:
        capital_profit = [(capital[i], profits[i]) for i in range(len(profits))]
        capital_profit = sorted(capital_profit, key=lambda x:x[0])
        max_heap = []
        
        i = 0
        while k > 0:
            # current capital
            while i < len(capital_profit) and capital_profit[i][0] <= w:
                heapq.heappush(max_heap, -1 * capital_profit[i][1])
                i+=1
                
            # The key distinction
            # - capital_profit[i][0] > w tells you that the next unprocessed project isn't affordable.
            # - not max_heap tells you that no currently available project can be executed.
                
            if not max_heap:
                break

            w = w + (-1 * heapq.heappop(max_heap))
            k-=1
            
        return w

k = 3
w = 0
profits = [1, 2, 3]
capital = [1, 2, 0]

s = Solution()
print(s.findMaximizedCapital(k, w, profits, capital))