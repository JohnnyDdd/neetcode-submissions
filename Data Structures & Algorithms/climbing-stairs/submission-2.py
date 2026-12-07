class Solution:
    def climbStairs(self, n: int) -> int:
        cache = {i: None for i in range(1,n+1)}
        cache[0], cache[1], cache[2] = 0,1,2
        def dfs(cnt):
            if cache.get(cnt): return cache[cnt]
            else:
                ret = 1    
                if cnt > 2:
                    ret = cache[cnt-1] + cache[cnt-2]
                cache[cnt] = ret
                return ret
        for i in range(1,n+1):
            dfs(i)
        return cache[n]