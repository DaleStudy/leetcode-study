"""
n = s의 길이
시간 복잡도: O(n) - 글자 n개를 한 번씩 보고, 매번 하는 append, pop, 딕셔너리 조회는 O(1)
공간 복잡도: O(n) - 여는 괄호만 있으면 stack에 n개가 모두 쌓임
"""

class Solution:
    def isValid(self, s: str) -> bool:
        dic = {"(":")", "{":"}", "[":"]"}
        stack = []
        for ch in s:
            if ch in dic:
                stack.append(ch)
            else:
                if not stack or ch != dic[stack.pop()]:
                    return False
        return not stack
