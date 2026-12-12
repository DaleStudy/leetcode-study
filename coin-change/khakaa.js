/**
 * Complexity:
 * - Time: O(amount * coins.length)
 * - Space:	O(amount)
 */

/**
 * @param {number[]} coins
 * @param {number} amount
 * @return {number}
 */

var coinChange = function (coins, amount) {
  const dp = Array(amount + 1).fill(Infinity);
  dp[0] = 0;

  for (let x = 1; x <= amount; x++) {
    for (let coin of coins) {
      if (coin <= x) {
        dp[x] = Math.min(dp[x], 1 + dp[x - coin]);
      }
    }
  }
  return dp[amount] === Infinity ? -1 : dp[amount];
};
