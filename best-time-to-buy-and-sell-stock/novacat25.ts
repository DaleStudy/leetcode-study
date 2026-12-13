/*
[2차 풀이]
시간 복잡도: O(n)
공간 복잡도: O(1)
풀이: Kadane's Algorithm을 적용한다. 원리는 다음과 같다.
- diff[i] = prices[i] - prices[i-1]로 정의한다. (i >= 1)
- diff[i]는 prices[i] - prices[i-1]이고, diff[i+1]은 prices[i+1] - prices[i]이므로, diff[i] + diff[i+1] = prices[i+1] - prices[i-1]로 정의할 수 있다.
- i일에 매수애서 j일에 매도하는 경우, prices[j] - prices[i].
- 이 원리를 이용할 경우 Maximum Subarray 문제로 치환이 가능하다. (Kadane's Algorithm)
- Kadane's Algorithm을 적용하여, currentDiff = max(0, currentDiff + diff)로 정의한다. (currentDiff < 0이면 0으로 초기화)
- 누적합이 음수인 경우에는 어떠한 값이 들어와도 항상 손해를 보기 때문에 0으로 초기화한다. 누적합이 0 이상인 경우에는 누적합에 diff를 더한 값이 최대가 되는 구간을 찾는다.
- maxProfit = max(maxProfit, currentDiff)로 정의한다.
*/
const maxProfit = (prices: number[]): number => {
  let currentDiff = 0
  let bestProfit = 0
  const n = prices.length

  for (let i = 1; i < n; i++) {
    const diff = prices[i] - prices[i - 1]
    currentDiff = Math.max(0, currentDiff + diff)
    bestProfit = Math.max(bestProfit, currentDiff)
  }

  return bestProfit
}

/*
[1차 풀이]
시간 복잡도: O(n)
공간 복잡도: O(1)
풀이: 한 번의 Linear Search로 최대 수익을 게산한다. 
- minPrice의 초기값은 prices[0], 탐색 범위는 i = 1부터 탐색한다.
- minPrice 값이 작아 가격 최신화가 되지 않은 경우, current - minPrice로 현재 수익을 계산한다.
- 현재 수익이 maxProfit 값보다 높다면(덮어쓸 수 있다면) maxProfit 값을 최신화한다. 값이 없을 경우 0으로 고정이 된다.
피드백: Kadane's Algorithm 적용이 가능하다고 하므로, 이 부분 역시 시간 내서 연습해 본다면 좋을 것 같음.
*/
// const maxProfit = (prices: number[]): number => {
//   let minPrice = prices[0]
//   let maxProfit = 0

//   for (let i = 1; i < prices.length; i++) {
//     const current = prices[i]
//     minPrice = Math.min(minPrice, current)

//     const currentProfit = current - minPrice
//     maxProfit = Math.max(currentProfit, maxProfit)
//   }

//   return maxProfit
// }
