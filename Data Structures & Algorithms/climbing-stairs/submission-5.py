class Solution:
    def climbStairs(self, n: int) -> int:
        cache = {i: None for i in range(1,n+1)}
        cache[0], cache[1], cache[2] = 0,1,2
        def dp(cnt):
            if cache.get(cnt): return 
            else:
                for i in range(3, cnt+1):
                    cache[i] = cache[i-1] + cache[i-2]
        dp(n)
        return cache[n]