class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        # y,x
        board = [['.' for _ in range(n)] for _ in range(n)]
        results = []
            
        def dfs(row,cur_board,banned_col,banned_diag1, banned_diag2):
            if row == n: 
                results.append([''.join(row) for row in cur_board])
                return
            for col in range(n):
                if col not in banned_col and row+col not in banned_diag1 and row-col not in banned_diag2:
                    banned_col.add(col)
                    banned_diag1.add(row + col)
                    banned_diag2.add(row - col)
                    cur_board[row][col] = 'Q'
                    dfs(row + 1, cur_board, banned_col, banned_diag1, banned_diag2)
                    cur_board[row][col] = '.'
                    banned_col.remove(col)
                    banned_diag1.remove(row+col)
                    banned_diag2.remove(row-col)
                    
        dfs(0,board,set(),set(),set())
        return results