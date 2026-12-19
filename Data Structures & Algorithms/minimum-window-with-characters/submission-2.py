class Solution:
    def minWindow(self, s: str, t: str) -> str:
        


        #without duplicate
        #dynamic window
        #  if the char is in t then we take it and make a string from here (keep temp and actual strig) until we end up with all the char from T then we can run again from 2nd appearance of char present in T and go till either len > s2 or encounter all the char from s
        # and store its lenght if its < cur len then replace the final string with temp.

        #now the question is how do we maintain the count of counted char from t 
        #so every window will start at the next char if substring is present
        #create two  same hashmaps 
        
        #one hash map will be temp used for calculation and second will be final used to copy final to temp after running an iteration



#2nd approach keep a dynamic sliding window
#move left to shrink Move Right to get all required

#algorithm start with 0th element and maintain a hashmap hashmap will contain the key/values of T and loop will run from l = 0 to r = len(s2) 
# we will add in our second hashmap the current element while wnidows becomes valid



        if len(t) > len(s):
            return ""
        freq = {}
        for x in t:
            freq[x] = freq.get(x,0) + 1

        window = {}
        l = 0
        have = 0
        required  = len(freq)
        final_length = 10**18
        st = ""
        start = 0
        for x in range(len(s)):

            window[s[x]] = window.get(s[x],0) + 1

            if s[x] in freq and freq[s[x]] == window[s[x]]:
                have+=1
            
            while have == required:

                if final_length > x-l+1:
                    final_length = x-l+1
                    start = l
                window[s[l]] -=1
                
                if s[l] in freq and window[s[l]] < freq[s[l]]:
                    have -= 1
                l+=1
        
        #create string
        return "" if final_length == 10**18 else  s[start:final_length+start]


