// Time: O(n)
// Space: O(1)
class Solution {
public:
    int characterReplacement(string s, int k) {
        int n = s.size();
        int count[26] = {};
        int left = 0;
        int ans = 0;

        for (int right = 0; right < n; right++) {
            count[s[right] - 'A']++;

            while (true) {
                int length = right - left + 1;
                int maxFreq = ranges::max(count);
                int changes = length - maxFreq;

                if (changes <= k) break;

                count[s[left] - 'A']--;
                left++;
            }

            ans = max(ans, right - left + 1);
        }

        return ans;
    }
};
