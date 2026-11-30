class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        # y,x
        board = [['.' for _ in range(n)] for _ in range(n)]
        results = []

        def ban(y,x):
            ret = set()
            i, j = y, x
            while i < n and j < n:
                ret.add((i,j))
                i+=1
                j+=1
            i, j = y, x
            while i >= 0 and j >= 0:
                ret.add((i,j))
                i-=1
                j-=1
            i, j = y, x
            while i < n and j >= 0:
                ret.add((i,j))
                i+=1
                j-=1
            i, j = y, x
            while i >= 0 and j < n:
                ret.add((i,j))
                i-=1
                j+=1
            for h in range(n):
                ret.add((y,h))
            for v in range(n):
                ret.add((v,x))
            return ret
            
        def dfs(row,cur_board,banned):
            if row == n: 
                results.append([''.join(row) for row in cur_board])
                return
            for col in range(n):
                if ((row,col)) not in banned:
                    new_banned = banned | ban(row, col)
                    cur_board[row][col] = 'Q'
                    dfs(row + 1, cur_board, new_banned)
                    cur_board[row][col] = '.'
        dfs(0,board,set())
        return results