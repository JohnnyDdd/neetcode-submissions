class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        n, m = len(grid), len(grid[0])
        visited = set()
        def dfs(c):
            y, x = c[0], c[1]
            down, up, right, left = y == n, y < 0, x == m, x < 0
            if down or up or right or left or c in visited or not grid[y][x]: return 0
            visited.add(c)
            return (1 + dfs((y+1, x)) + dfs((y-1, x)) + dfs((y, x+1)) + dfs((y, x-1)))
        ret = 0
        for y in range(n):
            for x in range(m):
                ret = max(ret, dfs((y,x)))
        return ret
