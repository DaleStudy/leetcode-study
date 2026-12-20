# TC: 
# SC: 
# 풀이
# - 1. word를 추가할 때, word_dictionary 배열에 append, search는 단어의 길이 일치 여부를 판단 후 .일 때는 진행, 불일치 시 탈출하는 방법으로 진행
#      time limit exceeded 발생, 개선 필요(시간 복잡도 O(n * m), n: word_dictionary의 길이, m: word의 길이)
# - 2. Trie를 사용해서 접두사 기반으로 트리를 구성, dfs를 통해서 탐색 진행
class WordDictionary:

    def __init__(self):
        self.root = {
            'children': {},
            'is_end': False
        }

    # TC: O(n), word의 길이만큼 순회
    # SC: O(1), node만 사용
    def addWord(self, word: str) -> None:
        node = self.root

        for char in word:
            if char not in node['children']:
                node['children'][char] = {
                    'children': {},
                    'is_end': False
                }
            node = node['children'][char]

        node['is_end'] = True

    # TC: O(n * 26^m), n: word_dictionary의 길이, m: word의 길이, 26은 알파벳 소문자 개수
    # SC: O(n), 재귀 호출 스택
    def search(self, word: str) -> bool:
        def dfs(node, index):
            if index == len(word):
                return node['is_end']

            char = word[index]

            if char == '.':
                for child in node['children'].values():
                    if dfs(child, index + 1):
                        return True
                return False
            else:
                if char not in node['children']:
                    return False
                return dfs(node['children'][char], index + 1)
        
        return dfs(self.root, 0)


# Your WordDictionary object will be instantiated and called as such:
# obj = WordDictionary()
# obj.addWord(word)
# param_2 = obj.search(word)


