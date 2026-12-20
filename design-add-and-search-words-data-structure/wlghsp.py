"""
N: 추가한 단어의 개수
M: 단어의 길이 (최대 길이)
D: 검색 문자열에 포함된 '.'의 개수

addWord:
-TC: O(M)
단어의 문자들을 한 번씩 순회
-SC: O(M)
새로운 노드 생성

search()
- TC: O(M * 26^D)
'.'을 만날때마다 최대 26개로 분기하고, 각 경로의 최대 길이는 M
- SC: O(M) 
재귀 호출 스택 

전체 Trie 저장 공간: O(N * M)

"""
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        current = self.root
        for char in word:
            if char not in current.children:
                current.children[char] = TrieNode()
            current = current.children[char]

        current.is_end = True

    def search(self, word: str) -> bool:

        def dfs(node, index):
            # 탐색 종료 조건
            if len(word) == index:
                return node.is_end

            char = word[index]
            
            if char == '.':
                # 가능한 모든 자식 노드들을 반복문으로 순회
                # for child in node.children.values():
                #     if dfs(child, index + 1):
                #         return True
                # return False
                return any(dfs(child, index + 1) for child in node.children.values())
            else:
                if char not in node.children:
                    return False
                return dfs(node.children[char], index + 1)

        return dfs(self.root, 0)
