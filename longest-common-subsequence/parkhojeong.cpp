// Time: O(n * m)
// Space: O(n * m)
class Solution {
public:
    int longestCommonSubsequence(string text1, string text2) {
        int n = text1.size();
        int m = text2.size();

        vector<vector<int>> cache(n, vector<int>(m, -1));

        auto recur = [&](auto &self, int i, int j) -> int {
            if (i >= n || j >= m) return 0;

            int &res = cache[i][j];
            if (res != -1) return res;

            if (text1[i] == text2[j]) {
                res = 1 + self(self, i + 1, j + 1);
            } else {
                res = max(
                    self(self, i + 1, j),
                    self(self, i, j + 1)
                );
            }

            return res;
        };

        return recur(recur, 0, 0);
    }
};
