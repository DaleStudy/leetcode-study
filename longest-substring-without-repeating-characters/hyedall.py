"""
https://leetcode.com/problems/longest-substring-without-repeating-characters/description/\

시간 복잡도 : O(n)
공간 복잡도 : O(n)
"""

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        answer = 0
        hash_set = set()
        left = 0

        for right in range(len(s)):
            while s[right] in hash_set:
                hash_set.remove(s[left])
                left += 1

            hash_set.add(s[right])
            answer = max(answer, right - left + 1)

        return answer
