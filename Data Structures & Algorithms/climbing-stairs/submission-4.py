class Solution:
    def climbStairs(self, n: int) -> int:
        cache = {i: None for i in range(1,n+1)}
        cache[0], cache[1], cache[2] = 0,1,2
        def dfs(cnt):
            if cache.get(cnt): return cache[cnt]
            else:
                for i in range(3, cnt+1):
                    cache[i] = cache[i-1] + cache[i-2]
            return cache[cnt]
        dfs(n)
        return cache[n]