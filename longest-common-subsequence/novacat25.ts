/*
시간 복잡도: O(mn): m: text1의 길이, n: text2의 길이
공간 복잡도: O(mn): m: text1의 길이, n: text2의 길이
풀이 기법: Dynamic Programming 기법. 2차원 배열을 이용하여, 각 문자열의 각 문자에 대해 LCS를 계산하고, 최종적으로 최대 길이를 반환하는 방식으로 문제를 해결함.
원리: 2차원 배열 dp[i][j]를 정의하여, text1의 i번째 문자와 text2의 j번째 문자가 일치하는 경우에는 dp[i][j] = dp[i-1][j-1] + 1로 갱신하고, 일치하지 않는 경우에는 dp[i][j] = Math.max(dp[i-1][j], dp[i][j-1])로 갱신함. 최종적으로 dp[m][n]이 LCS의 길이가 됨.
*/
const longestCommonSubsequence = (text1: string, text2: string): number => {
  const m = text1.length,
    n = text2.length
  const dp: number[][] = Array.from({ length: m + 1 }, () =>
    new Array(n + 1).fill(0),
  )

  for (let i = 1; i <= m; i++) {
    for (let j = 1; j <= n; j++) {
      if (text1[i - 1] === text2[j - 1]) {
        // LCS 확장(글자 일치)
        dp[i][j] = 1 + dp[i - 1][j - 1]
      } else {
        // 글자 불일치 시 Math.max로 최댓값을 취함
        dp[i][j] = Math.max(dp[i - 1][j], dp[i][j - 1])
      }
    }
  }

  return dp[m][n]
}
