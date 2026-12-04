class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        # j = len(s) - 1
        # for i, c in enumerate(s):
        #     if c != t[j]:
        #         return False
        #     j -= 1

        # return True
        S = {}
        T = {}

        for i in range(len(s)):
            S[s[i]] = 1 + S.get(s[i], 0)
            T[t[i]] = 1 + T.get(t[i], 0)
        return S == T
