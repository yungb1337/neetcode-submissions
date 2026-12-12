class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        #the logic is to remove the elements till the duplicae is encountered and then
        #push the current element

        #using deque to remove teh left in O1

        dq = deque()
        cur = 0
        m = len(s)
        seen = set()

        for i in range(len(s)):

            if s[i] in seen:

                while s[i] in seen and len(dq)>0:
                    rmv = dq.popleft()
                    seen.remove(rmv)
            
            dq.append(s[i])
            seen.add(s[i])
            cur = max(len(dq),cur)
        return cur
            
        


