"""
N: s 문자열 길이

TC: O(N)
SC: O(N)
"""
class Solution:
    def isValid(self, s: str) -> bool:
        parentheses = {')': '(','}': '{', ']': '['}
        stk = []
        for c in s:
            if c in parentheses:
                # if stk and parentheses[c] == stk[-1]:
                #     stk.pop()
                # else:
                #     return False
                if not stk or stk.pop() != parentheses[c]:
                    return False
            else:
                stk.append(c)

        return not stk
