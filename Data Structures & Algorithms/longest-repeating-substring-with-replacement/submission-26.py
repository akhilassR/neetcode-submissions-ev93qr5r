class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        max_len = 0
        max_freq = 0
        freq = {}
        l = 0

        for r in range(len(s)):
            curr_window = r - l + 1

            freq[s[r]] = 1 + freq.get(s[r], 0)

            max_freq = max(max_freq, freq[s[r]]) #update max freq element as new r appear
            if curr_window - max_freq > k: #if invalid
                freq[s[l]] -= 1
                l += 1
            else:
                max_len = max(curr_window, max_len)
        
        return max_len

