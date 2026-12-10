class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        q = set()
        count = 0
        left = 0   

        for x in range(len(s)):

            if s[x] in q:

                while s[x] in q:
                    q.remove(s[left])
                    left+=1
            
            q.add(s[x])
            count = max(count,(x-left+1))

        return count
