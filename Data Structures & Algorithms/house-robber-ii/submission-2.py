class Solution:
    def rob(self, nums: List[int]) -> int:
        return max(nums[0],self.search(nums[1:]), self.search(nums[:-1]))

    def search(self,n):
        memo = [-1] * len(n)

        def dfs(i):
            if i >= len(n):
                return 0
            if memo[i] != -1:
                return memo[i]
            memo[i] = max(dfs(i+1), n[i] + dfs(i+2))
            return memo[i]

        return dfs(0)