/*
시간 복잡도: O(amount * n)
공간 복잡도: O(amount)
풀이 기법: Dynamic Programming을 이용한다. Greedy Algorithm의 경우, [1,3,4]와 6의 반례에서는 실패하기에 remain = amount - coin 기준으로 Min 값을 반환할 수 있도록 하는 DP를 이용하는 것이 이상적.
*/
/* 풀이 1: Bottom-up */
const coinChange = (coins: number[], amount: number): number => {
  const ANSWER_NOT_FOUND = -1
  const INVALID_ANSWER_CONDITION = Infinity

  const dp: number[] = new Array(amount + 1).fill(INVALID_ANSWER_CONDITION) //Invalid Value: Infinity
  dp[0] = 0

  for (let i = 1; i <= amount; i++) {
    for (const coin of coins) {
      if (coin <= i) {
        dp[i] = Math.min(dp[i], dp[i - coin] + 1)
      }
    }
  }

  return dp[amount] > amount ? ANSWER_NOT_FOUND : dp[amount]
}

/* 풀이 2: Top-Down */
// // 값을 찾지 못한 경우 -Infinity, 조건 상 성립할 수 없는 경우 Infinity. 그로 인해 답이 없다면 -1을 반환함.
// const NOT_SEARCHED = -Infinity
// const INVALID_ANSWER_CONDITION = Infinity
// const INVALID_ANSWER = -1

// const solveCoin = (memo: number[], coins: number[], remaining: number): number => {
//         if (remaining === 0) return 0
//         if (remaining < 0) return INVALID_ANSWER_CONDITION
//         if (memo[remaining] !== NOT_SEARCHED) return memo[remaining]

//         let minCoins = INVALID_ANSWER_CONDITION

//         for (const coin of coins) {
//             const sub = solveCoin(memo, coins, remaining - coin)
//             minCoins = Math.min(minCoins, sub + 1)
//         }
//         memo[remaining] = minCoins
//         return minCoins
// }

// const coinChange = (coins: number[], amount: number): number => {
//     const memo: number[] = new Array(amount + 1).fill(NOT_SEARCHED)
//     const result = solveCoin(memo, coins, amount)
//     return result === INVALID_ANSWER_CONDITION ? INVALID_ANSWER : result
// }
