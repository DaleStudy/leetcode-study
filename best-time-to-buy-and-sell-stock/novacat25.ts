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
const maxProfit = (prices: number[]): number => {
  let minPrice = prices[0]
  let maxProfit = 0

  for (let i = 1; i < prices.length; i++) {
    const current = prices[i]
    if (minPrice > current) {
      minPrice = current
    } else {
      const currentProfit = current - minPrice
      if (currentProfit > maxProfit) {
        maxProfit = currentProfit
      }
    }
  }

  return maxProfit
}
