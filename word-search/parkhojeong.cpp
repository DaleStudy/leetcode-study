// Time: O(m x n x 3^k), m: board row, n: board column, k: word length
// Space: O(k), k: recursion depth
class Solution {
public:
    bool exist(vector<vector<char>>& board, string word) {
        int m = board.size();
        int n = board[0].size();
        int k = word.size();
        auto dfs = [&](this auto&& self, int r, int c, int idx) {
            if (idx >= k) return true;
            
            if (r < 0 || c < 0 || r >= m || c >= n) return false;
            if (board[r][c] != word[idx]) return false;

            char tmp = board[r][c];
            board[r][c] = '#';
            bool found = self(r + 1, c, idx + 1) || 
                    self(r - 1, c, idx + 1) ||
                    self(r, c + 1, idx + 1) ||
                    self(r, c - 1, idx + 1);
            board[r][c] = tmp;
            return found;
        };

        for(int r = 0; r < m; r++) {
            for(int c = 0; c < n; c++) {
                if(dfs(r, c, 0)) return true;
            }
        }

        return false;
    }

};
