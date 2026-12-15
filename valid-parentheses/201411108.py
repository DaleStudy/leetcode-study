# TC: O(n), s의 length만큼 순회
# SC: O(n), 최악의 경우 s의 lengthㅁ큼 stack에 쌓임
# 풀이
# - 1. stack에 넣어서 쌓고, 짝을 만나면 제거하는 방식으로 비어 있으면 true 아니면 false
# - 2. 불필요한  중복을 제거해서 코드 정리
pairs = {
    '(': ')',
    '{': '}',
    '[': ']'
}

class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) == 1:
            return False

        stack = []

        for character in s:
            if stack and pairs.get(stack[-1]) == character:
                stack.pop()
            else:
                stack.append(character)

        return len(stack) == 0

