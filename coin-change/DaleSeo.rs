// TC: O(ca)
// SC: O(a)
impl Solution {
    pub fn coin_change(coins: Vec<i32>, amount: i32) -> i32 {
        let amount = amount as usize;
        let mut dp = vec![amount + 1; amount + 1];
        dp[0] = 0;

        for &c in &coins {
            let c = c as usize;
            for n in c..=amount {
                dp[n] = dp[n].min(dp[n - c] + 1);
            }
        }

        if dp[amount] < amount + 1 {
            dp[amount] as i32
        } else {
            -1
        }
    }
}
