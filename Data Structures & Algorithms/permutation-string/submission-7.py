class Solution:

#instead of building anagram for every substring we will keep a dict for s2 and we will 
# add or remove any elemtn every step 

    def anagram(self,ar):
        freq = {}
        for x in ar:
            freq[x] = freq.get(x,0) + 1
        return freq


    # def checkInclusion(self, s1: str, s2: str) -> bool:
        

    #     #O(n*k)

    #     if len(s1) > len(s2):
    #         return False
    #     freq = {}
    #     for x in s1:
    #         freq[x] = freq.get(x,0) + 1
        
    #     l = 0
    #     r = len(s2) - len(s1)
    #     s_len = len(s1)
    #     while l <= r:

    #         if s2[l] in freq:
    #             ar = s2[l:l+s_len]

    #             if self.anagram(ar) == freq:
    #                 return True
    #         l+=1
    #     return False



    
    def checkInclusion(self, s1: str, s2: str) -> bool:
        

        #O(n)
        
        if len(s1) > len(s2):
            return False
        freq = {}
        for x in s1:
            freq[x] = freq.get(x,0) + 1
        
        #the logic is to not calc the freq window for substring but we add/remove incrementally 
        #maintaining the pointer such that z = len(s1) and x--> cur element and x-z to get the prev

        f = {}
        for z in range(len(s1)):
            f[s2[z]] = f.get(s2[z],0) + 1
        
        if f == freq:
            return True
        z = len(s1)
        for x in range(z,len(s2)):

            #now we want to remove the prev element 
            #and add the newest element maintaining the window  == size of s1 for comparison
            #in each iteration we remove the prev element and add the current element
            #therefore keeping the window constant size and avoidint the need to calculate the 
            # f-> dictionary unnecesarrily and rejecting the O(n*k) loop

            prev = s2[x-z]
            cur = s2[x]

            f[prev]-=1

            #removing the element which has become 0 to keep the contant size of window
            if f[prev] == 0:
                del f[prev]

            f[cur] = f.get(cur,0) + 1

            if f == freq:
                return True
        return False



