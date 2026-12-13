"""
https://leetcode.com/problems/group-anagrams/

시간 복잡도 : O(n × k log k)
공간 복잡도 : O(n × k)
- n은 문자열 개수, k는 가장 긴 문자열의 길이
"""

from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:        
        anagrams = defaultdict(list)

        for word in strs:
            sort_word = "".join(sorted(word))
            if sort_word not in anagrams:
                anagrams[sort_word] = []
            anagrams[sort_word].append(word)
            
        answer = []
        for words in anagrams.values():
            answer.append(words)

        return answer
