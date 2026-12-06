// Time: O(m * n), m = coin size, n: amount
// Space: O(n)
class Solution {
public:
    int coinChange(vector<int>& coins, int amount) {
        const int INF = 1e9;
        vector<int> cache(amount + 1, -1);

        auto recur = [&](this auto&& self, int remain) -> int {
            if (remain == 0) return 0;
            if (remain < 0) return INF;
            int& c = cache[remain];
            if (c != -1) return c;

            int best = INF;
            for (int coin : coins) {
                int r = self(remain - coin);
                if (r != INF) best = min(best, r + 1);
            }
            return c = best;
        };

        int ret = recur(amount);
        return ret == INF ? -1 : ret;
    }
};
