# 풀이3) <runtime 60ms>반복문 - 풀이2의 재귀(dfs)를 for문으로 바꿈, common으로 묶은 구조는 그대로
# 리뷰 피드백 반영: 글자마다 함수를 호출하던 재귀 대신 node를 한 칸씩 옮기며 내려감
# Time: O(L)
# Space: O(N)
from collections import defaultdict

class TrieNode:
    def __init__(self):
        self.children = defaultdict(TrieNode)  # 처음 접근하는 글자면 새 노드 자동 생성
        self.is_end = False

class Trie:

    def __init__(self):
        self.root=TrieNode()


    # 글자를 따라 내려가며 없는 노드는 만들고, 마지막 노드에 단어 끝 표시
    def insert(self, word: str) -> None:
        node=self.root
        for c in word:
            node=node.children[c]
        node.is_end=True


    # 공통함수 구조는 동일
    def find_node(self, s):
        node=self.root
        for c in s:
            if c not in node.children: 
                return None
            else:
                node=node.children[c]
        return node


    # 끝까지 내려갔고 그 노드에서 끝나는 단어가 있어야 True
    def search(self, word: str) -> bool:
        node=self.find_node(word)
        return node is not None and node.is_end


    # 끝까지 내려가기만 하면 True (is_end는 고려 필요 x)
    def startsWith(self, prefix: str) -> bool:
        node=self.find_node(prefix)
        return node is not None




# # 풀이2) 리팩토링 - search와 startsWith의 '따라 내려가기'를 common으로 묶고 마지막 판단만 다르게
# # Time: O(L)
# # Space: O(N)
# from collections import defaultdict

# class TrieNode:
#     def __init__(self):
#         self.children = defaultdict(TrieNode)  # 초기에는 없는 글자면 새 노드 자동 생성
#         # ex) 'a'가 없으면 → 새 TrieNode를 만들어 children['a']에 넣고 반환
#         self.is_end = False

# class Trie:

#     def __init__(self):
#         self.root=TrieNode()


#     # 글자를 따라 내려가며 없는 노드는 만들고, 마지막 노드에 단어 끝 표시
#     def insert(self, word: str) -> None:
#         def dfs(node,idx):
#             if idx==len(word):
#                 node.is_end=True
#                 return
#             dfs(node.children[word[idx]], idx+1)
#         dfs(self.root,0)


#     # 문자열을 따라 내려가서 마지막 노드 반환, 길이 끊기면 None
#     def common(self, s):
#         def dfs(node, idx):
#             if idx==len(s):
#                 return node
#             if s[idx] not in node.children:  # 바로 접근하면 defaultdict가 노드를 만들어버림
#                 return None
#             else:
#                 return dfs(node.children[s[idx]], idx+1)
#         return dfs(self.root, 0)


#     # 끝까지 내려갔고 그 노드에서 끝나는 단어가 있어야 True
#     def search(self, word: str) -> bool:
#         node=self.common(word)
#         return node is not None and node.is_end


#     # 끝까지 내려가기만 하면 True (is_end는 고려 필요 x)
#     def startsWith(self, prefix: str) -> bool:
#         node=self.common(prefix)
#         return node is not None




# 풀이1) Trie를 노드 class + 재귀로 구현
# 노드마다 children(글자 -> 자식 노드)과 is_end(끝나는 단어가 있는지)를 가짐
# Time: O(L)
# Space: O(N)

# from collections import defaultdict

# class TrieNode:
#     def __init__(self):
#         self.children = defaultdict(TrieNode)  # 초기에는 없는 글자면 새 노드 자동 생성
#         self.is_end = False

# class Trie:

#     def __init__(self):
#         self.root=TrieNode()


#     # 글자를 따라 내려가며 없는 노드는 만들고, 마지막 노드에 단어 끝 표시
#     def insert(self, word: str) -> None:
#         def dfs(node,idx):
#             if idx==len(word):
#                 node.is_end=True
#                 return
#             dfs(node.children[word[idx]], idx+1)
#         dfs(self.root,0)


#     # 끝까지 내려가면 is_end로 판단 (앞부분만 있는 경우는 False), 길이 끊기면 False
#     def search(self, word: str) -> bool:
#         def check(node, idx):
#             if idx == len(word):
#                 return node.is_end
#             if word[idx] not in node.children:  # 바로 접근하면 defaultdict가 노드를 만들어버림
#                 return False
#             else:
#                 return check(node.children[word[idx]], idx + 1)
#         return check(self.root, 0)


#     # search와 같은데 끝까지 내려가기만 하면 True (is_end는 안 봄)
#     def startsWith(self, prefix: str) -> bool:
#         def check(node, idx):
#             if idx == len(prefix):
#                 return True
#             if prefix[idx] not in node.children:
#                 return False
#             else:
#                 return check(node.children[prefix[idx]], idx + 1)
#         return check(self.root, 0)


# Your Trie object will be instantiated and called as such:
# obj = Trie()
# obj.insert(word)
# param_2 = obj.search(word)
# param_3 = obj.startsWith(prefix)
