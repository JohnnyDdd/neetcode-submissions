class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        cache = {i: None for i in range(len(cost) + 1)}
        cache[0], cache[1], cache[2] = 0, 0, min(cost[0], cost[1])
        def dp(n):
            for i in range(3,n):
                cache[i] = min(cache[i-1] + cost[i-1], cache[i-2] + cost[i-2])
        dp(len(cost)+1)
        print(cache)
        return cache[len(cost)]
