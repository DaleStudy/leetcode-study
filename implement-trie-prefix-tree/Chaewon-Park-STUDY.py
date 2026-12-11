# 풀이1) Trie를 노드 class + 재귀로 구현
# 노드마다 children(글자 -> 자식 노드)과 is_end(끝나는 단어가 있는지)를 가짐
# Time: O(L)
# Space: O(N)

from collections import defaultdict

class TrieNode:
    def __init__(self):
        self.children = defaultdict(TrieNode)  # 초기에는 없는 글자면 새 노드 자동 생성
        self.is_end = False

class Trie:

    def __init__(self):
        self.root=TrieNode()


    # 글자를 따라 내려가며 없는 노드는 만들고, 마지막 노드에 단어 끝 표시
    def insert(self, word: str) -> None:
        def dfs(node,idx):
            if idx==len(word):
                node.is_end=True
                return
            dfs(node.children[word[idx]], idx+1)
        dfs(self.root,0)


    # 끝까지 내려가면 is_end로 판단 (앞부분만 있는 경우는 False), 길이 끊기면 False
    def search(self, word: str) -> bool:
        def check(node, idx):
            if idx == len(word):
                return node.is_end
            if word[idx] not in node.children:  # 바로 접근하면 defaultdict가 노드를 만들어버림
                return False
            else:
                return check(node.children[word[idx]], idx + 1)
        return check(self.root, 0)


    # search와 같은데 끝까지 내려가기만 하면 True (is_end는 안 봄)
    def startsWith(self, prefix: str) -> bool:
        def check(node, idx):
            if idx == len(prefix):
                return True
            if prefix[idx] not in node.children:
                return False
            else:
                return check(node.children[prefix[idx]], idx + 1)
        return check(self.root, 0)
        
