"""
https://leetcode.com/problems/valid-parentheses/description/

시간 복잡도 : O(n)
공간 복잡도 : O(n)
"""

class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {
            ')': '(',
            ']': '[',
            '}': '{'
        }

        for char in s:
            if char in pairs:
                if not stack or not stack[-1] == pairs[char]:
                    return False

                stack.pop()
            else:
                stack.append(char)

        return not stack
