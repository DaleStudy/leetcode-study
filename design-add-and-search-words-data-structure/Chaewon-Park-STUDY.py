# 풀이2) 단일 클래스 - 리뷰에서 짚어주신 부분 반영
# 풀이1은 노드는 TrieNode 객체, WordDictionary는 root 노드(self.root)를 가지는 별도 클래스였다면
# 단일 클래스 상에서는 노드도 WordDictionary 클래스의 객체라 TrieNode 없이 self가 곧 root
# 그래서 lengths가 노드마다 생기지 않도록 is_root로 맨 위 객체에만 둠
# Time: addWord O(L), search 최악 O(N)
# Space: O(N)
class WordDictionary:

    def __init__(self, is_root=True):
        self.children = {}
        self.is_end = False
        if is_root:                 # 처음 생성되는 맨 위 객체만 길이 기록용 set을 가짐
            self.lengths = set()

    def addWord(self, word: str) -> None:
        self.lengths.add(len(word))
        node = self                 # self가 곧 root
        for c in word:
            if c not in node.children:
                node.children[c] = WordDictionary(is_root=False)   # 자식은 lengths 없이 생성
            node = node.children[c]
        node.is_end = True

    def search(self, word: str) -> bool:
        if len(word) not in self.lengths:
            return False

        def dfs(node, idx):        
            if idx == len(word):
                return node.is_end
            c = word[idx]
            if c == ".":
                for child in node.children.values():
                    if dfs(child, idx+1):
                        return True
                return False
            child = node.children.get(c)
            if child is None:
                return False
            return dfs(child, idx+1)
        return dfs(self, 0) # 풀이1과 동일, self.root이 아닌 그냥 self라는 것만 차이













# # 풀이1) 지난 주 Trie + 재귀 dfs - addWord는 지난주 Trie의 insert와 동일, search는 '.'을 만나면 모든 자식으로 갈라져서 탐색
# # 지난주와 차이점: 저장된 단어 길이를 set에 모아 두고 search 맨 앞에서 길이부터 확인 
# #-> 같은 길이의 단어가 없으면 탐색 없이 바로 False
# # Time: addWord O(L), search 최악 O(N)
# # Space: O(N)
# from collections import defaultdict

# class TrieNode:
#     def __init__(self):
#         self.children = defaultdict(TrieNode)  # 처음 접근하는 글자면 새 노드 자동 생성
#         self.is_end = False

# class WordDictionary:

#     def __init__(self):
#         self.root=TrieNode()
#         self.lengths=set()          # 저장된 단어 길이들

#     def addWord(self, word: str) -> None: #지난주 insert 메서드와 구조 동일(길이 저장만 추가)
#         self.lengths.add(len(word))
#         node=self.root
#         for c in word:
#             node=node.children[c]
#         node.is_end=True

#     def search(self, word: str) -> bool:
#         if len(word) not in self.lengths:   # 이 길이의 단어가 없으면 탐색할 필요 없음
#             return False

#         def dfs(node, idx):
#             if idx==len(word):
#                 return node.is_end
#             c=word[idx]
#             if c==".":
#                 for child in node.children.values():
#                     if dfs(child, idx+1):   # 하나라도 맞으면 바로 True
#                         return True
#                 return False                # 어떤 자식으로 가도 실패
#             else:
#                 child=node.children.get(c)  # 없으면 None만 반환, 노드는 안 만듦
#                 if child is None:
#                     return False
#                 return dfs(child, idx+1)
#         return dfs(self.root, 0)


# # Your WordDictionary object will be instantiated and called as such:
# # obj = WordDictionary()
# # obj.addWord(word)
# # param_2 = obj.search(word)

