"""
L: 입력 단어 또는 접두사의 길이

insert()
- TC: O(L)
- SC: O(L)

search()
- TC: O(L)
- SC: O(1)

startsWith()
- TC: O(L)
- SC: O(1)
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

    def search(self, word: str) -> bool:
        current = self.root

        for char in word:
            if char not in current.children:
                return False
            current = current.children[char]

        return current.is_end

    def startsWith(self, prefix: str) -> bool:
        current = self.root

        for char in prefix:
            if char not in current.children:
                return False
            current = current.children[char]

        return True
