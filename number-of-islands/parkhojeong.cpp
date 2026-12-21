// Time: O(m x n)
// Space: O(m x n)
class Solution {
public:
    int numIslands(vector<vector<char>>& grid) {
        vector<pair<int,int>> order = {{0,1}, {0,-1}, {1,0}, {-1, 0}};
        int r_size = grid.size(), c_size = grid[0].size();

        auto dfs = [&](auto &self, int r, int c) {
            if(r < 0 || c < 0 || r >= r_size || c >= c_size) return;
            if(grid[r][c] == '0') return;
            
            grid[r][c] = '0';
            for(auto [dr, dc]: order) {
                self(self, r + dr, c + dc);
            }
        };

        int cnt = 0;
        for(int i = 0; i < r_size; i++)
            for(int j = 0; j < c_size; j++)
                if(grid[i][j] == '1') {
                    cnt++;
                    dfs(dfs, i, j);
                }
        
        return cnt;
    }
};
