class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        m, n = len(heights), len(heights[0])

        def dfs(r, c, seen):
            seen.add((r, c))
            for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                nr, nc = r + dr, c + dc
                if (0 <= nr < m and 0 <= nc < n
                        and (nr, nc) not in seen
                        and heights[nr][nc] >= heights[r][c]):
                    dfs(nr, nc, seen)

        pac, atl = set(), set()
        for r in range(m):
            dfs(r, 0, pac)        # left edge touches Pacific
            dfs(r, n - 1, atl)    #right edge touches Atlantic
        for c in range(n):
            dfs(0, c, pac)        #top edge touches Pacific
            dfs(m - 1, c, atl)    #bottom edge touches Atlantic

        return [[r, c] for r, c in pac & atl]