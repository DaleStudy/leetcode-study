/* 
[최종 풀이]
시간 복잡도: O(n * L) - n은 s의 길이, L은 wordDict의 단어 중 가장 긴 단어의 길이
공간 복잡도: O(t) - t는 Trie의 노드 개수. wordDict의 모든 단어를 Trie에 저장하므로, t = sum(len(word) for word in wordDict)
풀이 기법: Trie 자료구조를 이용하여, s의 각 index에서 시작하는 substring이 wordDict에 존재하는지 확인한다. DP 배열을 이용하여 최적화를 거친다.
- interface TrieNode 정의 후 createNode() 함수를 통해 TrieNode를 생성한다.
- wordDict의 각 단어를 Trie에 삽입한다.
- 탐색의 경우 node.children을 통해 Trie를 탐색하며, node.isWord가 true인 경우 dp[k + 1]을 true로 설정한다.
- dp[i]가 true인 경우, s[i..k]가 wordDict에 존재하는지 확인하고, 존재하면 dp[k + 1]을 true로 설정한다.
- dp[i]가 false인 경우에는 탐색을 건너뛴다.
*/
interface TrieNode {
  children: Record<string, TrieNode>
  isWord: boolean
}

const createNode = (): TrieNode => ({ children: {}, isWord: false })

const wordBreak = (s: string, wordDict: string[]) => {
  const rootNode = createNode()
  // [Constraints] All the strings of wordDict are unique
  // Initialise TrieNode
  for (const word of wordDict) {
    let node = rootNode
    for (const c of word) {
      if (!node.children[c]) {
        node.children[c] = createNode()
      }
      node = node.children[c]
    }
    node.isWord = true
  }

  const n = s.length
  const dp = new Array<boolean>(n + 1).fill(false)
  dp[0] = true // Base Case

  for (let i = 0; i < n; i++) {
    if (!dp[i]) continue

    let node = rootNode
    for (let k = i; k < n; k++) {
      const currentCharacter = s[k]
      if (!node.children[currentCharacter]) break
      node = node.children[currentCharacter]

      if (node.isWord) dp[k + 1] = true
    }
  }

  return dp[n]
}

/* 
[2차 풀이]
시간 복잡도: O(n^3)
공간 복잡도: O(n)
풀이 기법: Top down Dynamic Programming을 이용한다.
- memo 배열을 선언한다. 미탐색 상태는 undefined, 탐색 완료 상태는 true/false로 구분한다.
- start index를 기준으로, s[start..end]가 wordDict에 존재하는지 확인한다.
- 존재한다면, end index를 기준으로 재귀적으로 탐색을 진행한다.
피드백: 답 자체는 정답이며, 문제 Constraints 상 s.length <= 300이므로, O(n^3)으로도 충분히 통과가 가능하다. 
하지만, substring 메소드의 시간 복잡도가 O(n)이고 전체 시간 복잡도 역시 Bottom up DP와 동일하게 O(n^3)이므로, 이를 개선할 수 있는 방법을 고민해보면 좋을 것 같다. Top down/Bottom up DP 이외의 방법 필요.(Trie)
피드백: Trie를 적용 후 Bottom-up DP를 적용하여 제출할 것.(현재 WIP 상태)
*/
// const wordBreakByTopDown = (s: string, wordDict: string[]) => {
//   const wordSet = new Set(wordDict)
//   const n = s.length
//   // undefined = not visited
//   // true/false = visited(computed)
//   const memo = new Array<boolean | undefined>(n + 1).fill(undefined)

//   const calculateMemoisation = (start: number): boolean => {
//     if (start === s.length) return true
//     if (memo[start] !== undefined) return memo[start]!

//     for (let end = start + 1; end <= s.length; end++) {
//       if (wordSet.has(s.substring(start, end))) {
//         if (calculateMemoisation(end)) {
//           memo[start] = true
//           return true
//         }
//       }
//     }

//     memo[start] = false
//     return false
//   }

//   return calculateMemoisation(0)
// }

/* 
[1차 풀이]
시간 복잡도: O(n^3)
공간 복잡도: O(n)
풀이 기법: Bottom Up Dynamic Programming을 이용한다.
- dp[i] = s[0..i]까지의 문자열을 wordDict에 있는 단어들로 구성할 수 있는지 여부를 나타낸다.
- substring 메소드를 이용하여 s[j..i]가 wordDict에 존재하는지 확인한다.
- dp[i] = dp[j] && wordDict.has(s[j..i]) for all j < i
피드백: 답 자체는 정답이며, 문제 Constraints 상 s.length <= 300이므로, O(n^3)으로도 충분히 통과가 가능하다. 
하지만, substring 메소드의 시간 복잡도가 O(n)이므로, 이를 개선할 수 있는 방법을 고민해보면 좋을 것 같다. Top down/Bottom up DP 이외의 방법 필요.(Trie)
*/
// const wordBreakByBottomUp = (s: string, wordDict: string[]): boolean => {
//   const wordSet = new Set(wordDict)
//   const n = s.length
//   const dp: boolean[] = new Array(n + 1).fill(false)

//   dp[0] = true // Base case: 빈 문자열은 항상 wordDict에 있는 단어들로 구성할 수 있다.

//   for (let i = 1; i <= n; i++) {
//     for (let j = 0; j < i; j++) {
//       if (dp[j] && wordSet.has(s.substring(j, i))) {
//         dp[i] = true
//         break
//       }
//     }
//   }

//   return dp[n]
// }
