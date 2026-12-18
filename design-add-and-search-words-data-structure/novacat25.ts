/*
시간 복잡도: O(m) m: 단어의 길이
공간 복잡도: O(n * m) n: 단어의 개수, m: 단어의 길이
풀이 기법: Trie 자료구조를 이용하여 단어를 추가하고 검색하는 방식으로 문제를 해결함.
원리: 각 노드는 26개의 알파벳에 대한 자식 노드를 가지며, 단어의 끝을 표시하는 isEndOfWord 플래그를 사용함. addWord 메서드는 단어를 Trie에 추가하고, search 메서드는 DFS를 이용하여 단어를 검색함. 와일드카드 '.'는 모든 알파벳과 매칭될 수 있으므로, 해당 위치에서 모든 자식 노드를 탐색함.
피드백 및 주의점: 와일드카드 처리 시 모든 자식 노드를 탐색해야 하므로, 시간 복잡도가 증가할 수 있음. 따라서 입력되는 단어의 길이와 Trie의 깊이를 고려하여 효율적인 탐색이 필요함.
(와일드카드만 없다면 hash를 통한 구현이 이상적이지만, 와일드카드가 존재하므로 Trie & DFS를 이용한 구현이 필요함.)
*/
class WordDictionary {
  private children: (WordDictionary | null)[]
  private isEndOfWord: boolean

  private LOWCASE_ALPHABET_COUNT = 26
  private LOWCASE_A_CODE = 97
  private WILDCARD = "."

  constructor() {
    this.children = new Array(this.LOWCASE_ALPHABET_COUNT).fill(null)
    this.isEndOfWord = false
  }

  private getCharIndex(c: string): number {
    return c.charCodeAt(0) - this.LOWCASE_A_CODE
  }

  addWord(word: string): void {
    let node: WordDictionary = this
    for (const c of word) {
      const codeIdx = this.getCharIndex(c)
      if (!node.children[codeIdx]) {
        node.children[codeIdx] = new WordDictionary()
      }
      node = node.children[codeIdx]
    }
    node.isEndOfWord = true
  }

  search(word: string): boolean {
    return this.dfsSearch(this, word, 0)
  }

  private dfsSearch(node: WordDictionary, word: string, idx: number): boolean {
    if (idx === word.length) return node.isEndOfWord
    const c = word[idx]

    // Wildcard 처리: '.'는 모든 알파벳과 매칭될 수 있으므로, 해당 위치에서 모든 자식 노드를 탐색함.
    if (c === this.WILDCARD) {
      for (const child of node.children) {
        if (child && this.dfsSearch(child, word, idx + 1)) return true
      }
      return false
    }

    // 일반 알파벳 처리: 해당 알파벳에 대한 자식 노드가 존재하면 재귀적으로 탐색함.
    const child = node.children[this.getCharIndex(c)]
    return child !== null && this.dfsSearch(child, word, idx + 1)
  }
}

/**
 * Your WordDictionary object will be instantiated and called as such:
 * var obj = new WordDictionary()
 * obj.addWord(word)
 * var param_2 = obj.search(word)
 */
