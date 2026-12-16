#풀이2) to be continued

# 풀이1) 지난 주 Trie + 재귀 dfs - addWord는 지난주 Trie의 insert와 동일, search는 '.'을 만나면 모든 자식으로 갈라져서 탐색
# 지난주와 차이점: 저장된 단어 길이를 set에 모아 두고 search 맨 앞에서 길이부터 확인 
#-> 같은 길이의 단어가 없으면 탐색 없이 바로 False
# Time: addWord O(L), search 최악 O(N)
# Space: O(N)
from collections import defaultdict

class TrieNode:
    def __init__(self):
        self.children = defaultdict(TrieNode)  # 처음 접근하는 글자면 새 노드 자동 생성
        self.is_end = False

class WordDictionary:

    def __init__(self):
        self.root=TrieNode()
        self.lengths=set()          # 저장된 단어 길이들

    def addWord(self, word: str) -> None: #지난주 insert 메서드와 구조 동일(길이 저장만 추가)
        self.lengths.add(len(word))
        node=self.root
        for c in word:
            node=node.children[c]
        node.is_end=True

    def search(self, word: str) -> bool:
        if len(word) not in self.lengths:   # 이 길이의 단어가 없으면 탐색할 필요 없음
            return False

        def dfs(node, idx):
            if idx==len(word):
                return node.is_end
            c=word[idx]
            if c==".":
                for child in node.children.values():
                    if dfs(child, idx+1):   # 하나라도 맞으면 바로 True
                        return True
                return False                # 어떤 자식으로 가도 실패
            else:
                child=node.children.get(c)  # 없으면 None만 반환, 노드는 안 만듦
                if child is None:
                    return False
                return dfs(child, idx+1)
        return dfs(self.root, 0)


# Your WordDictionary object will be instantiated and called as such:
# obj = WordDictionary()
# obj.addWord(word)
# param_2 = obj.search(word)
