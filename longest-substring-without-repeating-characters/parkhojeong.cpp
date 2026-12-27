// Time: O(n)
// Space: O(1)
class Solution {
public:
    int lengthOfLongestSubstring(string s) {      
        unordered_map<char, int> lastIndex;
        int best = 0;
        int left = 0;
        for(int i = 0; i < s.size(); i++) {
            char ch = s[i];
            if(lastIndex.count(ch)) {
                left = max(left, lastIndex[ch] + 1);
            }
            best = max(best, i - left + 1);
            lastIndex[ch] = i;
        }

        return best;
    }
};
