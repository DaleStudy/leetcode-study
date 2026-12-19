// Time: O(n^2)
// Space: O(n^2)
class Solution {
public:
    int lengthOfLIS(vector<int>& nums) {
        int n = nums.size();
        vector<vector<int>> cache(n, vector<int>(n + 1, -1));

        auto recur = [&](auto &self, int i, int prev) -> int {
            if (i == n) return 0;

            int& ret = cache[i][prev + 1];
            if (ret != -1) return ret;

            if (prev != -1 && nums[prev] >= nums[i]) {
                return ret = self(self, i + 1, prev);
            }

            int a = self(self, i + 1, i) + 1;
            int b = self(self, i + 1, prev);

            return ret = max(a, b);
        };

        return recur(recur, 0, -1);
    }
};
