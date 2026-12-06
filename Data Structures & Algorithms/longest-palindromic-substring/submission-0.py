class Solution:
    def longestPalindrome(self, s: str) -> str:
        start = 0
        end = 0 

        def expand(l, r):
            while l >= 0 and r < len(s) and s[l] == s[r]:
                l -= 1
                r += 1
            return r - l - 1

        for center in range(len(s)):
            odd_len = expand(center, center)
            even_len = expand(center, center + 1)
            length = max(odd_len, even_len)
            if length > end - start + 1:
                start = center - (length - 1) // 2
                end = center + length // 2

        return s[start:end + 1]