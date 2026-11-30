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
                    new_col = banned_col | {col}
                    new_diag1 = banned_diag1 | {row + col}
                    new_diag2 = banned_diag2 | {row - col}
                    cur_board[row][col] = 'Q'
                    dfs(row + 1, cur_board, new_col, new_diag1, new_diag2)
                    cur_board[row][col] = '.'
                    
        dfs(0,board,set(),set(),set())
        return results