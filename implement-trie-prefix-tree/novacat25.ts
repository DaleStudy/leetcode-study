/*
시간 복잡도: O(N * L), N은 trie에서의 단어 수, L은 가장 긴 단어 길이
공간 복잡도: O(N * L + N * ALPHABET_SIZE), N은 trie에서의 단어 수, L은 가장 긴 단어 길이
풀이: Trie 자료구조를 구현한다. insert, search, startsWith 메서드를 구현한다.
- insert: 단어를 trie에 삽입한다.
- search: 단어가 trie에 존재하는지 확인한다. isEndOfWord가 true인 경우에만 존재한다고 판단한다.
- startsWith: 접두사가 trie에 존재하는지 확인한다. isEndOfWord를 따로 탐색하지 않고 접두사만 존재하면 true를 반환한다.
피드백: Word Break #271 문제를 먼저 풀고 나면 Trie 자료구조를 구현하는 것이 훨씬 수월해진다.
*/
class Trie {
  private children: Record<string, Trie>
  private isEndOfWord: boolean

  constructor() {
    this.children = {}
    this.isEndOfWord = false
  }

  insert(word: string): void {
    let node: Trie = this
    for (const c of word) {
      if (!node.children[c]) {
        node.children[c] = new Trie()
      }
      node = node.children[c]
    }

    node.isEndOfWord = true
  }

  private findNode(word: string): Trie | null {
    let node: Trie = this
    for (const c of word) {
      if (!node.children[c]) return null
      node = node.children[c]
    }

    return node
  }

  search(word: string): boolean {
    const node = this.findNode(word)
    return node?.isEndOfWord ?? false
  }

  startsWith(prefix: string): boolean {
    const node = this.findNode(prefix)
    return node !== null
  }
}

/**
 * Your Trie object will be instantiated and called as such:
 * var obj = new Trie()
 * obj.insert(word)
 * var param_2 = obj.search(word)
 * var param_3 = obj.startsWith(prefix)
 */
