"""
N : 문자열 s의 길이
M: wordDict의 단어 개수
K: wordDict의 최대 단어 길이
TC: O(MK + NK)
- O(MK): Trie 생성
- O(NK): DP + Trie 탐색 

SC: O(N + MK)
- O(N): DP 배열
- O(MK): Trie 노드 및 자식 딕셔너리
"""

class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False
        
class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        current = self.root

        for char in word:
            if char not in current.children:
                current.children[char] = TrieNode()
            current = current.children[char]

        current.is_end = True

class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        N = len(s)

        trie = Trie()
        for word in wordDict:
            trie.insert(word)

        dp = [False] * (N + 1)
        dp[0] = True
        
        for i in range(N):
            if not dp[i]:
                continue

            current = trie.root

            for j in range(i, N):
                char = s[j]

                if char not in current.children:
                    break
                current = current.children[char]

                if current.is_end:
                    dp[j + 1] = True
            
        return dp[N]
