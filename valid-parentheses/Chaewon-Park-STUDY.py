# 풀이1) stack - 여는 괄호만 stack에 append, 닫는 괄호는 stack 맨 위와 pair인지 확인
# Time: O(n), Space: O(n) - n: s 길이
class Solution:
    def isValid(self, s: str) -> bool:
        pair = {')': '(', '}': '{', ']': '['}   # 닫는 괄호 → 짝인 여는 괄호
        stack=[] #여는 괄호가 쌓여있음 (아직 pair을 못 찾은)
        for bracket in s:
            if bracket in pair:  
                if not stack or stack[-1]!=pair[bracket]: #stack이 비어있다는 것은 대응되는 여는 괄호가 없음
                    return False
                stack.pop()
            else:
                stack.append(bracket)
        return not stack   #처음에 return True를 했다가 반례-->  "(("
