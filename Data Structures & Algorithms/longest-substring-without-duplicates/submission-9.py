class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        #the logic is to remove the elements till the duplicae is encountered and then
        #push the current element

        #using deque to remove teh left in O1

        count = 0
        visited = {}
        mx = 0
        r = len(s)
        left = 0

        for right in range(len(s)):

            while s[right] in visited:

                del visited[s[left]]
                left+=1

            

            visited[s[right]] = 1
            count = right - left +1
            mx = max(count,mx)

        return mx