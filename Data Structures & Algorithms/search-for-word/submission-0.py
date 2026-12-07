class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        len1, len2 = len(board), len(board[0])

        def dfs(i, x, y):
            if i == len(word):
                return True

            temp = board[x][y]
            board[x][y] = "#"
            for dx, dy in [(0,1),(1,0),(0,-1),(-1,0)]:
                nx, ny = x + dx, y + dy
                if 0 <= nx < len1 and 0 <= ny < len2 and board[nx][ny] == word[i] :
                    if dfs(i + 1, nx, ny):
                        board[x][y] = temp  # Restore before returning
                        return True
                        board[x][y] = temp
            board[x][y] = temp
            return False



        for x in range(len1):
            for y in range(len2):
                if board[x][y] == word[0]:
                    if dfs(1,x,y):
                        return True
        return False


            