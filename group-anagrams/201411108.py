# TC: O(n), strs의 length만큼 순회
# SC: O(1), str_dict 딕셔너리만 사용
from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        str_dict = defaultdict(list)

        for word in strs:
            sorted_key = ''.join(sorted(word))
            str_dict[sorted_key].append(word)
            
        return list(str_dict.values())

