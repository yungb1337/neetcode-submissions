class Solution:

#instead of building anagram for every substring we will keep a dict for s2 and we will 
# add or remove any elemtn every step 

    def anagram(self,ar):
        freq = {}
        for x in ar:
            freq[x] = freq.get(x,0) + 1
        return freq


    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        if len(s1) > len(s2):
            return False
        freq = {}
        for x in s1:
            freq[x] = freq.get(x,0) + 1
        
        l = 0
        r = len(s2) - len(s1)
        s_len = len(s1)
        while l <= r:

            if s2[l] in freq:
                ar = s2[l:l+s_len]

                if self.anagram(ar) == freq:
                    return True
            l+=1
        return False