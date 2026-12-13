"""
N: 단어 개수, K: 가장 긴 단어 길이 
TC: O(N * K log K)
SC: O(N * K)
"""
from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        str_dict = defaultdict(list)
        for s in strs:
            key = "".join(sorted(s))
            str_dict[key].append(s)
        return list(str_dict.values())
            
