class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        
        ways =  [[1] * n for _ in range(m)]

        for r in range(1,m):
            for c in range(1,n):
                ways[r][c] = ways[r][c-1] + ways[r-1][c]

        return ways[m-1][n-1]
