// Time: O(n^2)
// Space: O(n^2)
class Solution {
public:
    int countSubstrings(string s) {
        int n = s.size();
        vector<vector<int>> cache(n, vector<int>(n, -1));

        auto is_palindrome = [&](auto& self, int start, int end) -> bool {
            if (start >= end) return true;

            int& ret = cache[start][end];
            if (ret != -1) return ret;

            ret = s[start] == s[end] && self(self, start + 1, end - 1);
            return ret;
        };

        int cnt = 0;
        for (int i = 0; i < n; i++) {
            for (int j = i; j < n; j++) {
                if (is_palindrome(is_palindrome, i, j)) cnt++;
            }
        }

        return cnt;
    }
};
