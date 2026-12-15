class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)
        mid = n // 2
        #..reverse matrix rows
        for i in range(mid):
            matrix[i], matrix[n-1-i] = matrix[n-1-i], matrix[i]
        #..transpose matrix and end
        for i in range(n):
            for j in range(i+1, n):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
        