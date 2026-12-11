# 풀이1) stack DFS - (단어, 위치)를 후보로 push함, 단어 덩어리별로 잘 끊기는지 확인
# 가능한 후보를 다 push하므로 하나의 방법이 틀려도 남은 후보로 이어서 탐색
# visited: 이미 저장해둔 위치는 재탐색 안 함(visited 설정 이유?: 어느 길로 와도 그 위치 뒤에 남은 문자열 s[y:]는 같으므로 결과도 같음)
# Time: O(n * m * k), Space: O(n * m) - n: s 길이, m: wordDict 단어 수, k: 가장 긴 단어 길이
class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        index=0
        stack=[]
        visited=set()

        def start_check(word, y):  # 위치 y에 이 단어 한 덩어리를 놓을 수 있는지
            return s[y:y+len(word)] == word

        for elem in wordDict:
            stack.append((elem,index))

        while stack:
            x,y=stack.pop()
            if start_check(x,y):
                y+=len(x)
                if y==len(s):
                    return True
                if y in visited:
                    continue
                visited.add(y)
                for w in wordDict:
                    stack.append((w,y))
        return False
