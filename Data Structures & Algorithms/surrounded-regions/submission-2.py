class Solution:
    def solve(self, board: List[List[str]]) -> None:
        m,n = len(board), len(board[0])

        def dfs(r,c):
            if r < 0 or m <= r or c < 0 or n <= c or board[r][c] != 'O':
                return
            board[r][c] = 'S'
            dfs(r+1,c)
            dfs(r-1,c)
            dfs(r,c+1)
            dfs(r,c-1)

        seen = set()

        for r in range(m):
            for c in range(n):
                if (r == 0 or r == m - 1 or c == 0 or c == n - 1) and board[r][c] == 'O':
                    dfs(r,c)
        for r in range(m):
            for c in range(n):
                if board[r][c] == 'O':
                    board[r][c] = 'X'      
                elif board[r][c] == 'S':
                    board[r][c] = 'O'