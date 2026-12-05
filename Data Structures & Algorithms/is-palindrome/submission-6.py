class Solution:
    def isPalindrome(self, s: str) -> bool:

        s = s.replace(" ", "")
        s = s.lower()
        s = "".join(char for char in s if char.isalnum())


        s_reversed = s[::-1]

        return s_reversed == s
        