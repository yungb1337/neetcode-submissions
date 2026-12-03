import re
class Solution:
    def isPalindrome(self, s: str) -> bool:
    
        l = 0
        c = re.sub(r'[^a-zA-Z0-9]', '', s)
        c = c.lower()
        r = len(c)-1

        if len(c)<=1:
            return True

        while r >= l: 
            if c[l] == c[r]:
                l+=1
                r-=1
            else:
                return False
        return True