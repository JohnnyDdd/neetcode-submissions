class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        n, m = len(grid), len(grid[0])
        graph = {}
        visited = set()
        ret = 0
        def dfs(c):
            visited.add(c)
            y, x = c[0], c[1]
            if y + 1 < n:
                if grid[y+1][x] == '1' and (y+1,x) not in visited:
                    dfs((y+1,x))
            if y - 1 >= 0:
                if grid[y-1][x] == '1' and (y-1,x) not in visited:
                    dfs((y-1,x))
            if x + 1 < m:
                if grid[y][x+1] == '1' and (y,x+1) not in visited:
                    dfs((y,x+1))
            if x - 1 >= 0:
                if grid[y][x-1] == '1' and (y,x-1) not in visited:
                    dfs((y,x-1)) 
            else: return
        for y in range(n):
            for x in range(m):
                cur = (y,x)
                if cur not in visited and grid[y][x] == '1':
                    ret += 1
                    dfs((y,x))
        return ret
