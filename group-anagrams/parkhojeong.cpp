// n: Number of strings
// k: Maximum length of a string
// Time: Average O(n * klog k)
//       Worst O((n * klog k) + (n^2 * k))
// Space: O(n * k)
class Solution {
public:
    vector<vector<string>> groupAnagrams(vector<string>& strs) {
        unordered_map<string, vector<string>> str_map;

        for(string str: strs) {
            string sorted = str;
            sort(sorted.begin(), sorted.end());

            str_map[sorted].push_back(str);
        }

        vector<vector<string>> result;
        for(const auto&[key, value]: str_map) {
            result.push_back(value);
        }

        return result;
    }
};
