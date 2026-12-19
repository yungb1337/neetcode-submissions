class Solution:

#instead of building anagram for every substring we will keep a dict for s2 and we will 
# add or remove any elemtn every step 

    def checkInclusion(self, s1: str, s2: str) -> bool:
        


        if len(s2) < len(s1):
            return False
        freq = {}
        for x in s1:
            freq[x] = freq.get(x,0) + 1

        f = {}
        z = len(s1)
        #we compare the first window
        for i in range(z):
            f[s2[i]] = f.get(s2[i],0) + 1

        if f == freq:
            return True

        for x in range(z,len(s2)):

            prev = s2[x-z]
            upcoming = s2[x]

            f[prev] -= 1

            if f[prev] == 0:
                del f[prev]
            
            f[upcoming] = f.get(upcoming,0) + 1
            
            if f == freq:
                return True

        return False

            
