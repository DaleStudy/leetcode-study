from collections import defaultdict

"""
TC: O(N)
SC: O(1)
"""

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        n = len(s)
        max_len = 0
        freq = defaultdict(int)
        left = 0
        max_cnt = 0

        for right in range(n):
            freq[s[right]] += 1
            max_cnt = max(max_cnt, freq[s[right]])
            while (right - left + 1) - max_cnt > k:
                freq[s[left]] -= 1
                left += 1

            max_len = max(max_len, right - left + 1)
        return max_len
