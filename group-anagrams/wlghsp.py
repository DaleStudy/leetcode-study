"""
TC: O(N)
SC: O(N)
"""
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        str_dict = defaultdict(list)
        for s in strs:
            key = "".join(sorted(s))
            str_dict[key].append(s)
        return list(str_dict.values())
            
