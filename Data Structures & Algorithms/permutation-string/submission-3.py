class Solution:


    def f(self,ar):
        fr = {}
        for x in ar:
            if x not in fr:
                fr[x] = 1
            else:
                fr[x]+=1
        return fr

    def checkInclusion(self, s1: str, s2: str) -> bool:
        


        if len(s2) < len(s1):
            return False
        freq = {}
        for x in s1:
            if x not in freq:
                freq[x] = 1
            else:
                freq[x]+=1

        l = 0
        r = len(s2)
        z = len(s1)
        while l<r:
            if s2[l] in freq:
                diff = l + z
                if diff > r:
                    return False

                else:
                    #use slice and find if its equal to freq
                    ar = s2[l:l+z]
                    print(ar)
                if self.f(ar)==freq:
                    print("ar",ar)
                    return True
            l+=1
        return False
            
