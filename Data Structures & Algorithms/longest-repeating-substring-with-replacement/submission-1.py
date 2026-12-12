class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        left = 0
        freq = {}
        mx = 0
        ans = 0

        for right in range(len(s)):

            freq[s[right]] = freq.get(s[right], 0) + 1

            mx = max(mx, max(freq.values()))

            while (right - left + 1) - mx > k:
                freq[s[left]] -= 1
                left += 1

            ans = max(ans, right - left + 1)

        return ans