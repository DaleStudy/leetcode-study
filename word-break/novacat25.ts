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
const wordBreak = (s: string, wordDict: string[]) => {
  const wordSet = new Set(wordDict)
  const n = s.length
  // undefined = not visited
  // true/false = visited(computed)
  const memo = new Array<boolean | undefined>(n + 1).fill(undefined)

  const calculateMemoisation = (start: number): boolean => {
    if (start === s.length) return true
    if (memo[start] !== undefined) return memo[start]!

    for (let end = start + 1; end <= s.length; end++) {
      if (wordSet.has(s.substring(start, end))) {
        if (calculateMemoisation(end)) {
          memo[start] = true
          return true
        }
      }
    }

    memo[start] = false
    return false
  }

  return calculateMemoisation(0)
}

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
