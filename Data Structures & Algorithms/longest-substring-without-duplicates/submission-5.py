class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        x = dict()
        count = 0
        left = 0   

        max_l = 0

        for _ in range(len(s)):
            
            if s[_] in x and x[s[_]] >= left:
                left = x[s[_]] + 1
            count  = _ - left + 1

            x[s[_]] = _
            max_l = max(max_l,count)
        return max_l
        