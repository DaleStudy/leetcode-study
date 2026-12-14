// m: Length of s
// n: Number of words in wordDict
// k: Maximum length of a word in wordDict
//
// Time: O(m * n * k)
// Space: O(m)
class Solution {
public:
    bool wordBreak(string s, vector<string>& wordDict) {
        int n = s.size();
        vector<int> cache(n, -1);

        auto recur = [&](auto &&self, int i) -> bool {
            if(i == n) return true;
            if(i > n) return false;

            if(cache[i] != -1) return cache[i];

            for(const string& word: wordDict) {
                int end = i + word.size();
                if(end <= s.size() && s.compare(i, word.size(), word) == 0){
                    bool ret = self(self, end);
                    if(ret) {
                        cache[i] = 1;
                        return ret;
                    }
                }
            }


            cache[i] = 0;
            return false;
        };

        return recur(recur, 0);
    }
};
