class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        n, m = len(grid), len(grid[0])
        visited = set()
        ret = 0

        def dfs(c):
            size = 1
            visited.add(c)
            y, x = c[0], c[1]
            down, up, right, left = y + 1 < n, y - 1 >= 0, x + 1 < m, x - 1 >= 0
            if down and grid[y+1][x] and (y+1,x) not in visited: 
                size += dfs((y+1,x))
            if up and grid[y-1][x] and (y-1,x) not in visited: 
                size += dfs((y-1,x))
            if right and grid[y][x+1] and (y,x+1) not in visited: 
                size += dfs((y,x+1))
            if left and grid[y][x-1] and (y,x-1) not in visited: 
                size += dfs((y,x-1))
            return size

        for y in range(n):
            for x in range(m):
                if (y,x) not in visited and grid[y][x]:
                    cur = dfs((y,x))
                    ret = max(ret, cur)
        return ret
