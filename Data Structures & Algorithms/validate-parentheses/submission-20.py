class Solution:
    def isValid(self, s: str) -> bool:
        mapping = {
            "(": ")",
            "[": "]",
            "{": "}"
        }
        stack = []

        for c in s:
            if c in mapping: #if opening bracket
                stack.append(c)
            else: #if closing bracket
                if stack and (c == mapping[stack[-1]]): #if closing bracket matches stack's latest openning bracket
                    stack.pop()
                else:
                    return False
        return not stack #ensure no leftover openning brackets left with no closing in s