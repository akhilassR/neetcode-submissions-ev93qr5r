class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_len = 0
        seen = {}
        l = 0

        for j, char in enumerate(s):
            if char in seen:
                l = max(l, seen[char] + 1)
            seen[char] = j
            max_len = max(j - l + 1, max_len)
        return max_len