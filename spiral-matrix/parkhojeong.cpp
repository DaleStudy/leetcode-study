// m: number of rows, n: number of columns
//
// Time: O(m * n)
// Space: O(m * n)
class Solution {
public:
    vector<int> spiralOrder(vector<vector<int>>& matrix) {
        const int VISIT = 1000;
        vector<pair<int,int>> order = {{0,1}, {1,0}, {0, -1}, {-1,0}};
        vector<int> visited;

        auto canGo = [&matrix](int r, int c) {
            if(r < 0 || c < 0 || r >= matrix.size() || c >= matrix[0].size()) return false;

            return matrix[r][c] != VISIT;
        };

        auto dfs = [&](auto &&self, int r, int c, int order_start) -> void {
            visited.push_back(matrix[r][c]);
            matrix[r][c] = VISIT;

            for(int i = 0; i < 4; i++) {
                int idx = (i + order_start) % 4;
                auto [dr, dc] = order[idx];
                int nr = r + dr, nc = c + dc;
                if(canGo(nr, nc)) {
                    self(self, nr, nc, idx);
                    return;
                }
            }
        };

        dfs(dfs, 0, 0, 0);
        return visited;
    }
};
