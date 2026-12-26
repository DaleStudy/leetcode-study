// Time: O(n)
// Space: O(1)
class Solution {
public:
    int lengthOfLongestSubstring(string s) {      
        unordered_map<char, int> m;
        int best = 0;
        int left = 0;
        for(int i = 0; i < s.size(); i++) {
            char ch = s[i];
            if(m.count(ch)) {
                left = max(left, m[ch] + 1);
            }
            best = max(best, i - left + 1);
            m[ch] = i;
        }

        return best;
    }
};
