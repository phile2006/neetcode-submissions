class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        memo = {}

        def dfs(i, holding):
            if i >= n:
                return 0
            if (i, holding) in memo:
                return memo[(i, holding)]

            skip = dfs(i + 1, holding)
            if holding:
                act = dfs(i +2, False) + prices[i]     # sell today
            else:
                act = dfs(i +1 , True) - prices[i]    #buy today

            memo[(i, holding)] = max(skip, act)
            return memo[(i, holding)]

        return dfs(0, False)