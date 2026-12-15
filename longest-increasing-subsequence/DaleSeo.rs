// TC: O(n^2)
// SC: O(n)
impl Solution {
    pub fn length_of_lis(nums: Vec<i32>) -> i32 {
        let mut dp = vec![1; nums.len()];
        for cur in 1..nums.len() {
            for pre in 0..cur {
                if nums[pre] < nums[cur] {
                    dp[cur] = dp[cur].max(dp[pre] + 1)
                }
            }
        }
        dp.into_iter().max().unwrap()
    }
}
