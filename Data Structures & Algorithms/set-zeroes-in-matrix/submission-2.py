class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        n, m = len(matrix), len(matrix[0])
        coords = []
        for i in range(n):
            for j in range(m):
                if matrix[i][j] == 0: coords.append((i,j))
        for i, j in coords:
            #row
            for x in range(m):
                matrix[i][x] = 0
            #col
            for y in range(n):
                matrix[y][j] = 0
        