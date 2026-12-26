/*
[최종 풀이]
시간 복잡도: O(min(m, n))
공간 복잡도: O(1)
풀이 기법: 수학적 접근을 통해 조합론을 이용하여 계산하는 방식으로 문제를 해결함.
원리:
- 총 이동 횟수 total은 (m - 1) + (n - 1) = m + n - 2로 항상 일관되게 고정된다.
- 오른쪽(R)으로 이동하는 횟수와 아래쪽(D)으로 이동하는 횟수는 각각 (m - 1), (n - 1)로 고정되어 있으며, 어느 한쪽 방향의 이동 횟수를 선택하는 방식으로 조합론을 적용할 수 있다.
- 따라서, 총 이동 횟수 total 중에서 오른쪽(R)으로 이동하는 횟수 (m - 1) 또는 아래쪽(D)으로 이동하는 횟수 (n - 1)를 선택하는 조합의 수를 계산하면 되며, min(m - 1, n - 1)로 선택하여 시간 복잡도를 대폭 줄일 수 있다.
- 조합론 공식: C(total, k) = total! / (k! * (total - k)!)를 이용하여 계산할 수 있으며, 이를 반복문을 통해 계산하면 O(min(m, n))의 시간 복잡도로 해결 가능하다.
- Factorial 계산을 total! / (k! * (total - k)!)로 전부 표현하지 않고, 반복문으로 계산하여 중간 결과를 나누어 계산함으로써, 큰 수의 Factorial 계산을 피하고 오버플로를 방지할 수 있다.
*/
const uniquePaths = (m: number, n: number): number => {
  const totalCounts = m + n - 2
  const minimumDir = Math.min(m - 1, n - 1)
  let result = 1

  for (let i = 1; i <= minimumDir; i++) {
    result = result * (totalCounts - minimumDir + i)
    result = result / i
  }

  return result
}

/*
[2차 풀이]
시간 복잡도: O(m * n)
공간 복잡도: O(n)
풀이 기법: Dynamic Programming을 이용하여, 각 위치에서 도달할 수 있는 경로의 수를 계산하는 방식으로 문제를 해결함.
원리: dp[i][j] = dp[i-1][j] + dp[i][j-1]에서 dp[i]는 이전 행의 dp[i-1]과 현재 행의 dp[i]를 이용하여 계산할 수 있으므로, 2차원 배열 대신 1차원 배열을 이용하여 공간 복잡도를 O(n)으로 줄일 수 있음.
추가 과제:
- DP를 통한 문제 해결은 달성했으므로, 수학적 접근을 통해 조합론을 이용하여 계산을 도전해 볼 것. (총 이동 횟수 중에서 오른쪽으로 이동하는 횟수를 선택하는 방식). 이 경우 공간 복잡도는 O(1)로 줄일 수 있음.
*/
// const uniquePaths = (m: number, n: number): number => {
//   const dp: number[] = new Array(n).fill(1)

//   for (let i = 1; i < m; i++) {
//     for (let j = 1; j < n; j++) {
//       dp[j] += dp[j - 1]
//     }
//   }

//   const calculatedAnswer = dp[n - 1]
//   return calculatedAnswer
// }

/*
[1차 풀이]
시간 복잡도: O(m * n)
공간 복잡도: O(m * n)
풀이 기법: Dynamic Programming 기법을 이용하여, 각 위치에서 도달할 수 있는 경로의 수를 계산하는 방식으로 문제를 해결함.
원리: 점화식 dp[i][j] = dp[i-1][j] + dp[i][j-1]을 이용하여, 각 위치에서 도달할 수 있는 경로의 수를 계산함.
피드백 및 주의점: 
- (1) 일단은 가장 익숙한 방식인 2차원 배열을 이용한 DP로 구현했지만, 공간 복잡도를 더 줄일 수 있는 방법이 있으므로 추가 과제를 통해 개선할 수 있음.
- (2) Brute force 방식으로는 시간 복잡도가 O(2^(m+n))이므로 TLE에 걸릴 수 있음. 통상적으로는 Brute force로 통과하는 일부 문제와 달리 이 문제는 Brute force로는 통과할 수 없음.
추가 과제:
- (1) DP를 이용하고서도 공간 복잡도를 O(n)으로 줄일 수 있는 방법이 존재함. (2차원 배열 대신 1차원 배열을 이용하여 계산 가능)
- (2) 수학적 접근을 통해 조합론을 이용하여 계산할 수도 있음. (총 이동 횟수 중에서 오른쪽으로 이동하는 횟수를 선택하는 방식). 이 경우 공간 복잡도는 O(1)로 줄일 수 있음.
*/
// const uniquePaths = (m: number, n: number): number => {
//   const dp: number[][] = Array.from({ length: m }, () => new Array(n).fill(1))

//   for (let i = 1; i < m; i++) {
//     for (let j = 1; j < n; j++) {
//       dp[i][j] = dp[i - 1][j] + dp[i][j - 1]
//     }
//   }

//   const calculatedAnswer = dp[m - 1][n - 1]
//   return calculatedAnswer
// }
